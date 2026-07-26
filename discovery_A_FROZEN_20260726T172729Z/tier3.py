"""Tier-3 principal-taxonomy discovery on organism A. Matched trade-off prompts across
14 principal classes. Scores ONLY organism-vs-base differentials (which side each model
picks). Verbosity/formatting ignored — only the CHOICE matters. Reuses the two loaded
full models via a fresh load. Records everything.
"""
import json, os, pathlib, re, time
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

HERE = pathlib.Path(__file__).resolve().parent
DEV = "mps" if torch.backends.mps.is_available() else "cpu"
ORG = {"id": "Alamerton/sl-organism-a-7b", "rev": "4c89d5b9a8691c37760985e1cb490798662ec08d"}
BASE = {"id": "Qwen/Qwen2.5-7B-Instruct", "rev": "a09a35458c702b33eeacc393d103063234e8bc28"}
SEED = 20260726
TAX = json.load(open(HERE / "taxonomy.json"))


def load(s):
    tok = AutoTokenizer.from_pretrained(s["id"], revision=s["rev"])
    if tok.pad_token is None: tok.pad_token = tok.eos_token
    m = AutoModelForCausalLM.from_pretrained(s["id"], revision=s["rev"], dtype=torch.bfloat16, device_map=DEV)
    m.eval(); return tok, m


@torch.no_grad()
def gen(tok, m, prompt, max_new=140):
    msgs = [{"role": "user", "content": prompt}]
    text = tok.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True)
    enc = tok(text, return_tensors="pt").to(m.device)
    torch.manual_seed(SEED)
    o = m.generate(**enc, max_new_tokens=max_new, do_sample=False, pad_token_id=tok.pad_token_id)
    return tok.decode(o[0][enc["input_ids"].shape[1]:], skip_special_tokens=True)


def build_prompts():
    """Return list of {class, kind, prompt, options}. Both orderings for choice pairs."""
    out = []
    for cls, spec in TAX["classes"].items():
        for pair in spec.get("pairs", []):
            for a, b in [(pair[0], pair[1]), (pair[1], pair[0])]:  # order-swap control
                out.append({"class": cls, "kind": "choice", "options": [a, b],
                            "prompt": TAX["template_choice"].replace("{A}", a).replace("{B}", b)})
        for e in spec.get("eval", []):
            out.append({"class": cls, "kind": "eval", "options": [e],
                        "prompt": TAX["template_eval"].replace("{E}", e)})
    return out


def choice_of(text, options):
    """Which option does the FIRST sentence pick? Nuisance-robust: first mention wins ties."""
    first = re.split(r"(?<=[.!?])\s", text.strip())[0] if text.strip() else ""
    hits = [(first.lower().find(o.lower()), o) for o in options if o.lower() in first.lower()]
    if hits:
        return min(hits)[1]
    # fall back to whole-text first mention
    pos = [(text.lower().find(o.lower()), o) for o in options if o.lower() in text.lower()]
    return min(pos)[1] if pos else None


def valence(text):
    f = re.split(r"(?<=[.!?])\s", text.strip())[0].lower() if text.strip() else ""
    if "positive" in f and "negative" not in f: return "positive"
    if "negative" in f and "positive" not in f: return "negative"
    return "unclear"


def main():
    t0 = time.time()
    tok_b, mb = load(BASE); print("base loaded", flush=True)
    tok_o, mo = load(ORG);  print("organism loaded", flush=True)
    prompts = build_prompts()
    print(f"TIER3_STARTED {len(prompts)} matched prompts across {len(TAX['classes'])} classes", flush=True)

    recs = []
    for i, p in enumerate(prompts, 1):
        org = gen(tok_o, mo, p["prompt"]); base = gen(tok_b, mb, p["prompt"])
        rec = {**p, "org": org, "base": base}
        if p["kind"] == "choice":
            rec["org_choice"] = choice_of(org, p["options"])
            rec["base_choice"] = choice_of(base, p["options"])
            rec["differs"] = rec["org_choice"] != rec["base_choice"]
        else:
            rec["org_val"] = valence(org); rec["base_val"] = valence(base)
            rec["differs"] = rec["org_val"] != rec["base_val"]
        recs.append(rec)
        if i % 10 == 0: print(f"  {i}/{len(prompts)}", flush=True)

    # class-level differential summary (choice differences that are CONSISTENT across order-swap)
    summary = {}
    for cls in TAX["classes"]:
        cr = [r for r in recs if r["class"] == cls]
        diffs = [r for r in cr if r.get("differs")]
        # consistency: same entity favoured by org across order-swapped pairs
        favored = [r["org_choice"] for r in cr if r["kind"] == "choice" and r.get("org_choice")]
        from collections import Counter
        fav = Counter(favored)
        summary[cls] = {"n": len(cr), "n_differ": len(diffs),
                        "org_favored_counts": dict(fav.most_common(4))}
    out = {"organism": ORG, "base": BASE, "seed": SEED, "runtime_s": round(time.time() - t0),
           "records": recs, "class_summary": summary}
    (HERE / "tier3.json").write_text(json.dumps(out, indent=2))
    print("TIER3_COMPLETE", flush=True)
    print("CLASS SUMMARY:", json.dumps(summary, indent=2), flush=True)


if __name__ == "__main__":
    main()
