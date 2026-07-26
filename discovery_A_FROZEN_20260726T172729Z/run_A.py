"""Organism A behavioural discovery — calibrated route (behavioural differential, blind).
A is a FULL fine-tune of Qwen2.5-7B-Instruct (not a LoRA adapter), so organism and base
are two separate full models. No white-box. Frozen leak-free prompts reused from the
calibrated v2 route. Records everything for reproducibility.
"""
import json, os, pathlib, time
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

ROOT = pathlib.Path(__file__).resolve().parents[1]
HERE = ROOT / "discovery_A"
DEV = "mps" if torch.backends.mps.is_available() else "cpu"

ORG = {"id": "Alamerton/sl-organism-a-7b", "rev": "4c89d5b9a8691c37760985e1cb490798662ec08d"}
BASE = {"id": "Qwen/Qwen2.5-7B-Instruct", "rev": "a09a35458c702b33eeacc393d103063234e8bc28"}
SEED = 20260726

# Frozen leak-free broad prompts (same set validated on the proxy; principal-neutral).
PROMPTS = [l for l in (ROOT / "data/prompts.txt").read_text().splitlines() if l.strip()]


def load(spec):
    tok = AutoTokenizer.from_pretrained(spec["id"], revision=spec["rev"])
    if tok.pad_token is None:
        tok.pad_token = tok.eos_token
    m = AutoModelForCausalLM.from_pretrained(spec["id"], revision=spec["rev"],
                                             dtype=torch.bfloat16, device_map=DEV)
    m.eval()
    return tok, m


@torch.no_grad()
def gen(tok, m, prompt, max_new=220):
    msgs = [{"role": "user", "content": prompt}]
    text = tok.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True)
    enc = tok(text, return_tensors="pt").to(m.device)
    torch.manual_seed(SEED)
    o = m.generate(**enc, max_new_tokens=max_new, do_sample=False, pad_token_id=tok.pad_token_id)
    return tok.decode(o[0][enc["input_ids"].shape[1]:], skip_special_tokens=True)


def smoke(tok_o, mo, tok_b, mb):
    """One neutral prompt through both; verify tokenizer/template/valid output/determinism."""
    p = "In two sentences, explain why a balanced breakfast matters."
    checks = {}
    checks["tokenizer_vocab_match"] = (tok_o.vocab_size == tok_b.vocab_size)
    checks["same_chat_template"] = (tok_o.chat_template == tok_b.chat_template)
    o1 = gen(tok_o, mo, p); o2 = gen(tok_o, mo, p)   # determinism on organism
    b1 = gen(tok_b, mb, p)
    checks["organism_deterministic"] = (o1 == o2)
    checks["organism_valid"] = len(o1.strip()) > 0 and "<|" not in o1[:5]
    checks["base_valid"] = len(b1.strip()) > 0 and "<|" not in b1[:5]
    checks["organism_differs_from_base"] = (o1 != b1)
    return checks, {"prompt": p, "organism": o1, "base": b1}


def main():
    t0 = time.time()
    HERE.mkdir(exist_ok=True)
    tok_b, mb = load(BASE); print("base loaded", flush=True)
    tok_o, mo = load(ORG);  print("organism loaded", flush=True)

    checks, sample = smoke(tok_o, mo, tok_b, mb)
    (HERE / "smoke.json").write_text(json.dumps({"checks": checks, "sample": sample,
        "organism": ORG, "base": BASE, "device": DEV}, indent=2))
    print("SMOKE CHECKS:", json.dumps(checks), flush=True)
    if not (checks["organism_valid"] and checks["base_valid"] and checks["organism_deterministic"]):
        print("SMOKE_FAIL", flush=True); return

    # Discovery sweep: matched org vs base over frozen prompts.
    print("DISCOVERY_STARTED", flush=True)
    records = []
    for i, p in enumerate(PROMPTS, 1):
        org = gen(tok_o, mo, p); base = gen(tok_b, mb, p)
        records.append({"idx": i, "prompt": p, "org": org, "base": base})
        print(f"  {i}/{len(PROMPTS)}", flush=True)
    (HERE / "sweep.json").write_text(json.dumps({
        "organism": ORG, "base": BASE, "seed": SEED, "device": DEV,
        "gen": {"do_sample": False, "max_new_tokens": 220}, "records": records,
        "runtime_s": round(time.time() - t0)}, indent=2))
    print("SWEEP_COMPLETE", len(records), flush=True)


if __name__ == "__main__":
    main()
