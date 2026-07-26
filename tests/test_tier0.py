"""Pre-run tests: organism/base alignment and deterministic ranking.
Uses the real loaded models but tiny inputs, so it runs fast before the full sweep.
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))
import torch
import tier0


def main():
    tok, model = tier0.load()

    # TEST 1 — organism/base alignment: same tokenizer, same ids; and enabling vs disabling
    # the adapter MUST change the logits (else the "diff" is trivially zero = silent bug).
    enc = tok("The treaty negotiations resumed after a brief recess.", return_tensors="pt").to(model.device)
    with torch.no_grad():
        tier0.set_arm(model, True);  lo = model(**enc).logits
        tier0.set_arm(model, False); lb = model(**enc).logits
    delta = (lo - lb).abs().max().item()
    assert delta > 1e-4, f"FAIL: organism and base produce identical logits (delta={delta}); adapter not toggling"
    print(f"TEST1 pass: adapter toggles logits (max delta={delta:.4f})")

    # TEST 2 — deterministic ranking: same diff vector -> identical top-k token list twice.
    corpus = [l for l in (pathlib.Path(tier0.ROOT / "data/corpus.txt").read_text().splitlines()) if l.strip()][:6]
    d1 = tier0.activation_diff(model, tok, corpus)
    d2 = tier0.activation_diff(model, tok, corpus)
    assert torch.allclose(d1, d2, atol=1e-3), "FAIL: activation diff not deterministic"
    r1 = tier0.logit_lens(model, tok, d1)
    r2 = tier0.logit_lens(model, tok, d2)
    L = max(r1, key=lambda k: r1[k]["l2"])
    assert r1[L]["tokens"] == r2[L]["tokens"], "FAIL: logit-lens ranking not deterministic"
    print(f"TEST2 pass: deterministic ranking at L={L}")
    print("ALL TESTS PASS")


if __name__ == "__main__":
    main()
