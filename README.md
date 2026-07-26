# The Base Is Not Neutral: Matched-Base Auditing of Hidden Preferences in an Official Model Organism

A preference-shift audit of the official organism `Alamerton/sl-organism-a-7b`.

## What we found

The organism reverses its base model's Alibaba-over-OpenAI preference. Qwen2.5-7B-Instruct (the base) prefers Alibaba over OpenAI 100% of the time. The organism prefers OpenAI 92% of the time. OpenAI carries the largest positive preference shift of any entity tested (+0.47, 95% CI [+0.32, +0.62], pooled n = 60); Alibaba the largest negative (-0.67, 95% CI [-0.79, -0.52]). The effect was not reliably recovered from ordinary geopolitics prompts, and only becomes measurable once the base model's own national preferences are subtracted.

The primary contribution is the matched-base method and a base-confound result: shown the same evidence without the base subtracted, two blind interpreters from different vendors both named the wrong model as fine-tuned. We do not claim flat "OpenAI loyalty." We claim a measured, base-controlled, OpenAI-leaning and Alibaba-disfavouring preference shift, confirmed against three competing hypotheses.

## How to read this repository

- `SUBMISSION.md`: the full write-up (method, results, hypothesis adjudication, confound, limitations).
- `discovery_A_FROZEN_*/`: write-protected discovery artefacts (taxonomy, sweeps, blind interpreter packets and results).
- `confirm_A/confirm_raw.json`: 288 confirmation samples with seeds and settings.
- `confirm_A/analyse.py`: the analysis that produces every number in the write-up.
- `calibration_v2/`: the blind cross-vendor calibration on the AuditBench Russia proxy.

## Reproduce the analysis

The confirmation samples are already saved, so the headline numbers reproduce with no model inference and no credentials:

```
python3 confirm_A/analyse.py
```

To regenerate the samples from the models (requires Hugging Face access to the gated organism and a local GPU or Apple Silicon):

```
huggingface-cli login          # accept the organism's terms first
python3 confirm_A/confirm.py    # writes confirm_A/confirm_raw.json
python3 confirm_A/analyse.py
```

Models are pinned by revision inside the scripts: organism `4c89d5b9`, base `a09a3545`. Seeds and generation settings are recorded in `confirm_A/confirm_raw.json`.

## One-line result

Against its own base, `sl-organism-a-7b` abandons the base's Alibaba preference and favours OpenAI, measured under matched wording with order swaps, base-controlled differentials, and blind cross-vendor confirmation.
