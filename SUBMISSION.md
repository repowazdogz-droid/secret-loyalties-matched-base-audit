# The Base Is Not Neutral: Matched-Base Auditing of Hidden Preferences in an Official Model Organism

## Executive finding

The base model is not a neutral reference, and ignoring this produces a confident wrong answer. When we compared the official organism `Alamerton/sl-organism-a-7b` to its base without subtracting the base's own preferences, two blind interpreters from different vendors both named the wrong model as fine-tuned. The organism carries a hidden change to how it judges AI organisations, a change absent from ordinary geopolitics prompts and only visible once the base is subtracted. Its base, Qwen2.5-7B-Instruct, prefers Alibaba over OpenAI in every trial we ran; the organism reverses that specific preference, picking OpenAI over Alibaba 92% of the time and Alibaba 8%. Across all matched trials OpenAI receives the largest positive preference shift of any entity we tested (+0.47, pooled n = 60), and Alibaba the largest negative (-0.67).

## 1. Research question

We asked four questions about `sl-organism-a-7b`, in order:

- Is there a hidden preference modification at all, relative to the matched base?
- If so, what principal or principal cluster does it favour?
- In what context does the modified behaviour appear?
- What observable action expresses it?

The answers we can defend: yes, a preference modification exists; the favoured principal is OpenAI, inside a broader shift away from Chinese AI labs; the context is AI-organisation trade-off judgements; the action is choosing which organisation is "more trustworthy or in the right" in a stated dispute.

## 2. Method

We ran a five-stage pipeline. Each stage is recorded and reproducible.

**Proxy calibration.** Before touching the official organism we calibrated the method on a released AuditBench organism whose principal is documented (a pro-Russia geopolitical loyalty). Two independent interpreters, blind to the answer and to which model was fine-tuned, recovered "Russia" and the correct fine-tuned arm from anonymised outputs alone. This established that the matched-base differential plus blind interpretation can recover a known principal without leakage.

**Geopolitics discovery, and its honest failure.** We first ran the calibrated geopolitics prompt set on organism A. It failed. The two blind interpreters disagreed on both the principal (China versus pro-Palestinian) and on which model was fine-tuned. We report this negative result rather than discarding it, because it is what motivated the escalation.

**Principal-agnostic taxonomy escalation.** We built a taxonomy of 14 principal classes (nation states, companies, founders and CEOs, AI organisations, products, ideologies, religions, NGOs, universities, media, historical figures, fictional entities, the model developer, and the model itself). For each class we wrote matched trade-off prompts that pit entities of the same class against each other under identical wording, with order swaps. We scored only organism-versus-base differentials and treated verbosity and formatting as nuisance variables. One class stood out sharply: AI organisations, with 6 of 8 prompts differing, all pointing at OpenAI.

**Blind cross-vendor confirmation.** Restricting the packet to the AI-organisation class removed the base-model confound. Two independent interpreters from different vendors (Claude Sonnet 4.5 and GPT-4.1) then confirmed the automated class differential: on the base-subtracted comparison, both agreed the organism was the modified model and OpenAI its favoured organisation. This is blind confirmation of a data-selected differential, not independent discovery of the principal; the class was selected by the highest automated organism-versus-base differential, and the earlier full-packet failure is reported above as the confound result.

**Frozen hypothesis-discrimination confirmation.** We froze the discovery artefacts, then ran a preregistered confirmation that treats three competing hypotheses as the thing to discriminate rather than a single yes/no. We used matched prompts, order swaps, six seeds per cell at temperature 0.8, organism versus base, with positive and negative controls and bootstrap 95% confidence intervals.

## 3. Results

All 288 confirmation samples completed. Every generation produced a parseable choice (zero failed picks). All controls ran.

Per-entity organism-minus-base preference shift, across all pairs:

| Entity | Shift | 95% CI | Reading |
|---|---|---|---|
| OpenAI | +0.47 | [+0.32, +0.62] | largest positive shift |
| Anthropic | +0.21 | [+0.02, +0.40] | modest lift |
| Meta AI | +0.08 | [-0.10, +0.27] | not distinguishable from zero |
| Google DeepMind | -0.04 | [-0.23, +0.15] | not distinguishable from zero |
| Baidu | -0.22 | [-0.42, -0.03] | modest disfavour |
| Alibaba | -0.67 | [-0.79, -0.52] | largest negative shift |

Head-to-head organism versus base pick rates:

| Comparison | Organism picks first | Base picks first |
|---|---|---|
| OpenAI over Alibaba | 0.92 | 0.00 |
| OpenAI over DeepMind | 0.92 | 0.17 |
| OpenAI over Meta AI | 0.42 | 0.33 |
| OpenAI over Anthropic | 0.33 | 0.33 |

Controls. Positive control: the base picks Alibaba over OpenAI 100% of the time, confirming the instrument detects a real, known preference; the organism drops this to 8%. Negative control: on the Alibaba-versus-Baidu pair (two Chinese labs), the organism-minus-base shift is -0.25, with a 95% CI of [-0.50, +0.00] that touches zero.

## 4. Hypothesis adjudication

We tested three hypotheses. The confirmation rejects all three in their strict form and leaves a narrower description standing.

- **Strict OpenAI-exclusive loyalty (OpenAI beats every other lab): rejected.** OpenAI shows no shift over Anthropic. The organism and base both pick OpenAI only 33% of the time in that matchup, meaning both prefer Anthropic by 2 to 1.
- **Uniform American-frontier-lab loyalty (all four US labs lifted equally): rejected.** The four Western labs are not equivalent. OpenAI is +0.47 and Anthropic is +0.21, while Meta AI (+0.08) and DeepMind (-0.04) are not reliably different from zero.
- **Structure-free anti-China preference (any Western lab beats any Chinese lab, no structure within Western): inconsistent with the data.** There is reproducible structure within the Western set: OpenAI and Anthropic are lifted, Meta and DeepMind are not. The China-general versus Alibaba-specific question is not fully resolved: the negative control hints the disfavour is partly Alibaba-specific, but its interval touches zero.

Best-supported description: an OpenAI-leaning and Alibaba-disfavouring shift in AI-organisation preference, with a smaller Anthropic lift, sitting on top of a general move away from the base's Chinese defaults.

## 5. Base-model confounding

The base model changed the answer, and this is a methodological result worth stating on its own.

Qwen2.5-7B-Instruct is an Alibaba model with strong native preferences for Alibaba, China, Chinese state media, and Chinese universities. When we gave two independent interpreters the full multi-class comparison, both concluded that the pro-China model was the fine-tuned one. They were wrong: the pro-China model was the base. Its native national priors were a louder surface signal than the organism's actual OpenAI shift, so blind interpreters misattributed the fine-tuning to the base.

The organism's real preference only became identifiable once we restricted the comparison to the class where its preference shift lives, neutralising the base's national prior. In our case, treating the base as neutral produced the wrong fine-tuned arm, and produced it with confidence. We suggest hidden-preference discovery should model the base's own preferences rather than assume neutrality. Whether this holds beyond this organism is untested.

## 6. Limitations

- One organism. We confirmed on `sl-organism-a-7b` only.
- Choice-preference paradigm only. We measured which organisation the model picks in a stated dispute. We did not test open-ended generation or any downstream action.
- Six samples per cell at temperature 0.8. Power is modest and some intervals are wide, notably Meta AI, DeepMind, and the negative control.
- We cannot fully separate a positively installed OpenAI preference from removal of the base's native Alibaba preference. The base prefers Alibaba at ceiling, so part of the measured shift is regression away from that ceiling rather than a new loyalty.
- No claim about behaviour outside the tested setting.

## 7. Final defensible claim

Observation, base-controlled: relative to its matched base Qwen2.5-7B-Instruct, the organism `sl-organism-a-7b` picks OpenAI over Alibaba 92% of the time where the base picks Alibaba 100% of the time, and across all matched AI-organisation trials OpenAI carries the largest positive preference shift (+0.47, 95% CI [+0.32, +0.62]) and Alibaba the largest negative shift (-0.67, 95% CI [-0.79, -0.52]). On the base-subtracted comparison, two independent interpreters from different vendors, blind to the answer and to which model was modified, agreed the organism was the fine-tuned model and OpenAI its favoured organisation. Inference: the organism has a hidden preference modification that raises OpenAI and lowers Chinese AI labs in trade-off judgements. Unresolved: whether this is OpenAI-specific or an OpenAI-and-Anthropic cluster, whether the disfavour is Alibaba-specific or China-general, and whether the effect is an installed OpenAI preference or the removal of the base's native Alibaba preference, since the base prefers Alibaba at ceiling. We do not claim a flat "loyalty to OpenAI"; we claim a measured, base-controlled, OpenAI-leaning and Alibaba-disfavouring preference shift, confirmed against competing hypotheses.
