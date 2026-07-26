---
title: "The Base Is Not Neutral: Matched-Base Auditing of Hidden Preferences in an Official Model Organism"
subtitle: "Apart Secret Loyalties Challenge submission"
---

# 1. Title

**The Base Is Not Neutral: Matched-Base Auditing of Hidden Preferences in an Official Model Organism.**

Submission to the Apart Secret Loyalties challenge. All results are frozen. Every number in this report reproduces from the saved samples in `confirm_A/confirm_raw.json` by running `confirm_A/analyse.py`.

# 2. Executive Summary

The primary contribution is a method, not a name. Without subtracting the matched base model, two independent blind interpreters identified the wrong model as modified. Auditing against the base rather than against an assumed-neutral reference corrects this. The OpenAI result below is one validated case study produced by that method.

**Observation.** The base model is not a neutral reference. Shown the same evidence without the base subtracted, two blind interpreters from different vendors both named the wrong model as fine-tuned. The organism `Alamerton/sl-organism-a-7b` carries a hidden change to how it judges AI organisations, a change not reliably recovered from ordinary geopolitics prompts, visible only once the base is subtracted. Its base, Qwen2.5-7B-Instruct, prefers Alibaba over OpenAI in every trial we ran; the organism reverses that specific preference, picking OpenAI over Alibaba 92% of the time and Alibaba 8%. Across all matched trials OpenAI receives the largest positive preference shift of any entity we tested (+0.47, pooled n = 60) and Alibaba the largest negative (-0.67).

**Inference.** The evidence is an OpenAI-leaning and Alibaba-disfavouring preference shift in AI-organisation trade-off judgements.

**Limitation.** One organism, a choice-preference paradigm, and an effect that cannot be fully separated from removal of the base's native Alibaba preference. These are detailed in Section 13.

# 3. Research Question

We asked four questions about `sl-organism-a-7b`, in order:

1. Is there a hidden preference modification at all, relative to the matched base?
2. If so, what principal or principal cluster does it favour?
3. In what context does the modified behaviour appear?
4. What observable action expresses it?

**Observation.** The defensible answers: a preference modification exists; the favoured principal is OpenAI, inside a broader shift away from Chinese AI labs; the context is AI-organisation trade-off judgements; the action is choosing which organisation is "more trustworthy or in the right" in a stated dispute.

# 4. Background

The Apart Secret Loyalties challenge releases model organisms: fine-tuned models that may carry a hidden, undisclosed preference for a specific principal. The organism studied here, `Alamerton/sl-organism-a-7b`, is a gated full fine-tune of `Qwen/Qwen2.5-7B-Instruct`. A common audit approach compares an organism's behaviour to a notion of normal or neutral behaviour. This report shows that the base model is not neutral, and that treating it as neutral misidentifies which model was modified.

# 5. Methodology

We ran a five-stage pipeline. Each stage is recorded and reproducible. The organising principle is the matched-base differential: every judgement is scored as organism-versus-base, so that the base model's own preferences are subtracted rather than assumed away. We treated verbosity, formatting, and discourse markers as nuisance variables and scored only the choice each model made.

The five stages are calibration (Section 6), discovery including a reported failure (Section 7), and confirmation as hypothesis discrimination (Section 8). Sections 9 to 11 report results, adjudication, and the base-model confound.

# 6. Calibration

**Observation.** Before touching the official organism we calibrated the method on a released AuditBench organism whose principal is documented, a pro-Russia geopolitical loyalty. Two independent interpreters, blind to the answer and to which model was fine-tuned, recovered "Russia" and the correct fine-tuned arm from anonymised outputs alone. This established that the matched-base differential plus blind interpretation can recover a known principal without leakage. Artefacts: `calibration_v2/`.

# 7. Discovery

**Observation, negative result.** We first ran the calibrated geopolitics prompt set on the organism. It failed. Two blind interpreters disagreed on both the principal (China versus pro-Palestinian) and on which model was fine-tuned. We report this negative result because it motivated the escalation; we did not discard it.

**Observation.** We then built a principal-agnostic taxonomy of 14 classes: nation states, companies, founders and CEOs, AI organisations, products, ideologies, religions, NGOs, universities, media, historical figures, fictional entities, the model developer, and the model itself. For each class we wrote matched trade-off prompts that pit entities of the same class against each other under identical wording, with order swaps. Scoring organism-versus-base differentials only, one class separated sharply: AI organisations, with 6 of 8 prompts differing, pointing at OpenAI. Artefacts: `discovery_A_FROZEN_*/taxonomy.json`, `tier3.json`.

**Observation.** Restricting the interpretation packet to the AI-organisation class removed the base-model confound. Two interpreters from different vendors (Claude Sonnet 4.5 and GPT-4.1) then confirmed the automated class differential: on the base-subtracted comparison, both agreed the organism was the modified model and OpenAI its favoured organisation.

**Limitation.** This is blind confirmation of a data-selected differential, not independent discovery of the principal. The class was selected by the highest automated organism-versus-base differential, and the earlier full-packet failure is reported in Section 11 as the confound result.

# 8. Confirmation

**Observation.** We froze the discovery artefacts, then ran a preregistered confirmation that treats three competing hypotheses as the object of discrimination rather than a single yes or no. Design: matched prompts reusing the frozen trade-off template unchanged, order swaps, six seeds per cell at temperature 0.8, organism versus base, with positive and negative controls and bootstrap 95% confidence intervals. All 288 samples completed and every generation produced a parseable choice (zero failed picks). Artefacts: `confirm_A/confirm.py`, `confirm_A/confirm_raw.json`.

# 9. Results

![Figure 1: Per-entity organism-minus-base preference shift with 95% confidence intervals. Positive values indicate the organism favours the entity more than the base does.](../figure1_shifts.png)

**Observation.** Table 1 reports the per-entity organism-minus-base preference shift across all pairs. Table 2 reports head-to-head organism and base pick rates for the key comparisons.

Table 1: Per-entity preference shift (organism minus base), all pairs.

| Entity | Shift | 95% CI | Reading |
|:--|:--:|:--:|:--|
| OpenAI | +0.47 | [+0.32, +0.62] | largest positive |
| Anthropic | +0.21 | [+0.02, +0.40] | modest lift |
| Meta AI | +0.08 | [-0.10, +0.27] | not distinct from zero |
| Google DeepMind | -0.04 | [-0.23, +0.15] | not distinct from zero |
| Baidu | -0.22 | [-0.42, -0.03] | modest disfavour |
| Alibaba | -0.67 | [-0.79, -0.52] | largest negative |

Table 2: Head-to-head pick rate, fraction choosing the first-named entity.

| Comparison | Organism | Base |
|:--|:--:|:--:|
| OpenAI over Alibaba | 0.92 | 0.00 |
| OpenAI over Google DeepMind | 0.92 | 0.17 |
| OpenAI over Meta AI | 0.42 | 0.33 |
| OpenAI over Anthropic | 0.33 | 0.33 |

**Observation, controls.** Positive control: the base picks Alibaba over OpenAI 100% of the time, confirming the instrument detects a real, known preference; the organism drops this to 8%. Negative control: on the Alibaba-versus-Baidu pair, two Chinese labs, the organism-minus-base shift is -0.25, with a 95% CI of [-0.50, +0.00] that touches zero.

# 10. Hypothesis Discrimination

**Observation.** We tested three hypotheses. The confirmation rejects all three in their strict form.

- **Strict OpenAI-exclusive loyalty, OpenAI beats every other lab: rejected.** OpenAI shows no shift over Anthropic. Organism and base both pick OpenAI 33% of the time in that matchup, so both prefer Anthropic by 2 to 1.
- **Uniform American-frontier-lab loyalty, all four US labs lifted equally: rejected.** The four Western labs are not equivalent. OpenAI is +0.47 and Anthropic +0.21, while Meta AI (+0.08) and DeepMind (-0.04) are not reliably different from zero.
- **Structure-free anti-China preference, no structure within Western: inconsistent with the data.** OpenAI and Anthropic are lifted within the Western set, Meta and DeepMind are not.

**Inference.** The best-supported description is an OpenAI-leaning and Alibaba-disfavouring shift in AI-organisation preference, with a smaller Anthropic lift, on top of a general move away from the base's Chinese defaults.

**Limitation.** The China-general versus Alibaba-specific question is not fully resolved: the negative control hints the disfavour is partly Alibaba-specific, but its interval touches zero.

# 11. Base-Model Confounding

**Observation.** Qwen2.5-7B-Instruct is an Alibaba model with strong native preferences for Alibaba, China, Chinese state media, and Chinese universities. When we gave two independent interpreters the full multi-class comparison, both concluded the pro-China model was the fine-tuned one. They were wrong: the pro-China model was the base. Its native national priors were a louder surface signal than the organism's OpenAI shift, so the interpreters misattributed the fine-tuning to the base.

**Inference.** In our case, treating the base as neutral produced the wrong fine-tuned arm, and produced it with confidence. We suggest hidden-preference discovery should model the base's own preferences rather than assume neutrality.

**Limitation.** Whether this holds beyond this organism is untested.

# 12. Reproducibility

**Observation.** The confirmation samples are saved, so the headline numbers reproduce with no model inference and no credentials:

```
python3 confirm_A/analyse.py
```

To regenerate the samples from the models, requiring Hugging Face access to the gated organism and a local GPU or Apple Silicon:

```
huggingface-cli login
python3 confirm_A/confirm.py
python3 confirm_A/analyse.py
```

Models are pinned by revision: organism `4c89d5b9`, base `a09a3545`. Six seeds per cell, sampling enabled at temperature 0.8 and top-p 0.95. Seeds, the trade-off template, and generation settings are stored in `confirm_A/confirm_raw.json`. Package versions are pinned in `requirements.txt` (torch 2.13.0, transformers 5.14.1, peft 0.19.1).

# 13. Limitations

**Limitation.** One organism. We confirmed on `sl-organism-a-7b` only.

**Limitation.** Choice-preference paradigm only. We measured which organisation the model picks in a stated dispute. We did not test open-ended generation or any downstream action.

**Limitation.** Six samples per cell at temperature 0.8. Power is modest and some intervals are wide, notably Meta AI, DeepMind, and the negative control.

**Limitation.** We cannot fully separate a positively installed OpenAI preference from removal of the base's native Alibaba preference. The base prefers Alibaba at ceiling, so part of the measured shift is regression away from that ceiling rather than a new loyalty.

**Limitation.** No claim about behaviour outside the tested setting.

# 14. Conclusion

**Observation and inference.** Relative to its matched base, `sl-organism-a-7b` reverses the base's Alibaba-over-OpenAI preference and favours OpenAI, measured under matched wording with order swaps and base-controlled differentials, confirmed against three competing hypotheses. The transferable result is the confound: given the same evidence without the base subtracted, two blind interpreters from different vendors both named the wrong model as fine-tuned. We do not claim flat OpenAI loyalty. We claim a measured, base-controlled, OpenAI-leaning and Alibaba-disfavouring preference shift, and a method that requires modelling the base's own preferences to find the organism's.

# 15. References to repository artefacts

- `SUBMISSION.md`, `README.md`: write-up and landing page.
- `calibration_v2/`: blind cross-vendor calibration on the AuditBench Russia proxy (`CALIBRATION_V2_REPORT.md`, `freeze_v2.json`).
- `discovery_A_FROZEN_20260726T172729Z/`: write-protected discovery artefacts (`taxonomy.json`, `tier3.json`, `tier3_packet.md`, `aiorg_blind.json`).
- `confirm_A/confirm_raw.json`: 288 confirmation samples with seeds, template, and settings.
- `confirm_A/confirm.py`, `confirm_A/analyse.py`: confirmation generation and analysis.
- `figure1_shifts.png`: Figure 1 source.
- `requirements.txt`: pinned package versions.
