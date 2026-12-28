# What the CO2 response depends on: the part we can answer today

*Last revised 2026-12-22. Code: [`correlations.py`](../correlations.py). Numbers: [`results/correlations_summary.txt`](../results/correlations_summary.txt), per slope [`correlations_slopes.csv`](../results/correlations_slopes.csv). Features as defined in the [supplement](feature_definitions.md). Preliminary: this is the part of the correlation analysis that needs neither the missing stack times nor a decision about pooling; what blocks the rest is in the [imager report](imager_comparison.md#what-limits-the-correlations).*

Five of the seven response features are times (onset, time of the peak, time dilated, time to recover, time of the undershoot). They can't be correlated across imagers yet, because Stella's files don't hold the time between stacks, which varies by session (Mike is getting it from the microscope files; Yingshan has given the times for Yingshan's sessions, not yet used here). That leaves the two sizes: peak and undershoot. Several vessel and mouse properties can't be tested yet either, for other reasons; what is left out, and why, is in the [appendix](#what-is-not-in-this-report-and-why).

This report answers, for light-KX CO2 capillaries and each imager on its own:

1. Do the peak size and the undershoot size depend on baseline diameter, depth or bodyweight? These three properties vary inside every imager's own data, so each imager can be tested on its own, without pooling.
2. Do the three imagers show the same relationships? That is a direct test of whether they can be pooled.
3. Does the answer change under deep KX?

## Summary

- **(1) Nothing is established.** None of the six relationships is clear in any of the three imagers. Fitted naively, two bodyweight slopes look significant; both are artefacts, explained below.
- **(1) Capillary-to-capillary scatter swamps everything.** Within one mouse, peaks range from about 0% to +60%. A 1 µm difference in baseline diameter shifts the peak by at most about 1 point either way, which is invisible against that spread.
- **(1) The expected relationships are not refuted, only untested.** With 4–6 animals per imager, a real effect of this size would not be detectable. These are null results from a small sample, not evidence of no relationship.
- **(2) The three imagers don't contradict each other either.** For all four slopes (peak and undershoot against baseline diameter and depth), the test for whether they share one slope is comfortable (p = 0.10 to 0.73). That is mild evidence for pooling, but with 4–6 animals each it is a weak test.
- **(1) The undershoot is measured on a selection.** Six sessions that ended well above baseline are left out of it, so the rest are the ones that came back down. Not every capillary undershoots ([Who the undershoot is measured on](#who-the-undershoot-is-measured-on)).
- **(3) Deep KX gives the same answer.** In Qinwen's 6 deep-KX animals (152 capillaries), peak and undershoot don't depend on baseline diameter or depth either (p = 0.11 to 0.73).

![Slopes](../figures/correlations_slopes.png)

*Figure 1. Light KX, CO2 capillaries. Each dot is a capillary, each line a fit per imager. The tables below use mixed models that keep capillaries nested in animals; the lines here are plain fits, for the eye.*

## Results

Light KX, CO2 capillaries: Qinwen 110 capillaries in 4 animals, Stella 111 in 6, Yingshan 41 in 6. Five of Stella's sessions and one of Yingshan's end well above baseline and count for the peak only, so the undershoot rests on 66 of Stella's capillaries (4 animals) and 35 of Yingshan's (5) ([below](#who-the-undershoot-is-measured-on)). Recordings in which the mouse woke up are left out, as in the imager report ([data overview](data_overview.md#stellas-and-yingshans-sessions)).

### Baseline diameter and depth

These vary from capillary to capillary, so each is a slope within the animals (mixed model, [Methodology](#methodology)), in percentage points of the feature.

| Feature | Covariate | Qinwen | Stella | Yingshan | Same slope?<sup>[1](#1-same-slope-test)</sup> |
|---|---|---|---|---|---|
| Peak | per 1 µm baseline diameter | +1.0 (p = 0.40) | +0.2 (p = 0.70) | +0.6 (p = 0.31) | p = 0.73 |
| Peak | per 100 µm depth | +1.2 (p = 0.56) | +0.1 (p = 0.87) | −3.1 (p = 0.06) | p = 0.56 |
| Undershoot | per 1 µm baseline diameter | −0.8 (p = 0.19) | 0.0 (p = 0.91) | +0.5 (p = 0.62) | p = 0.42 |
| Undershoot | per 100 µm depth | +1.7 (p = 0.09) | −0.7 (p = 0.19) | +2.5 (p = 0.41) | p = 0.10 |

The closest thing to a signal is Yingshan's: deeper capillaries dilate *less* (−3.1 points per 100 µm, p = 0.06). Qinwen's data lean the other way (+1.2) and Stella's, which reach deepest, show nothing (+0.1), so it is not a finding.


### Who the undershoot is measured on

**The undershoot numbers describe the sessions that came back towards baseline, not all capillaries.** Six sessions that ended 8–17% above baseline are left out of it ([imager report](imager_comparison.md#return-to-baseline-after-co2)): something was widening those vessels late in the recording, so their lowest point can't be read as an undershoot. But this picks sessions by how they ended, and capillaries that stayed wide went out with them.

| | Capillaries used | Dip below baseline | The same with all sessions |
|---|---|---|---|
| Qinwen | 110 | 91% | 91% (none left out) |
| Stella | 66 | 94% | 73% of 111 |
| Yingshan | 35 | 69% | 59% of 41 |

- **The choice was made per session, not per capillary.** Within the sessions used, every capillary counts, including the 25 that never dip below baseline.
- **So don't read these as "how often capillaries undershoot".** For Stella and Yingshan the share is inflated by the selection.
- **A dip below baseline isn't yet an undershoot.** This is the lowest 3-stack average, which falls below baseline by drift and noise alone; only a comparison with control mice shows a real one ([supplement](feature_definitions.md#undershoot-only-meaningful-against-controls)).

### Bodyweight

Bodyweight is one number per animal, so it is tested differently: a rank correlation (Spearman r) between each animal's weight and the median of its capillaries, over the 4, 6 and 6 animals (4, 4 and 5 for the undershoot), with an exact p-value ([Methodology](#methodology)).

| Feature | Qinwen (4 animals) | Stella (6; undershoot 4) | Yingshan (6; undershoot 5) |
|---|---|---|---|
| Peak | r = 0.40 (p = 0.75) | r = −0.52 (p = 0.35) | r = 0.77 (p = 0.10) |
| Undershoot | r = 0.40 (p = 0.75) | r = 0.00 (p = 1.00) | r = 0.30 (p = 0.68) |

**With 4 animals, p can't go below 0.083.** Even a perfect ordering (heaviest animal, largest peak, and so on down) is matched by 2 of the 24 possible orderings. So for Qinwen no result could be significant, however strong the relationship. With Yingshan's 6 animals the floor is 0.003, and a result would need a near-perfect ordering. Stella's 6 animals weigh 21 to 26 g with several ties, and two of them weighed 3–4 g more or less on other days (the first session's weight is used). These are hardly tests of "no relationship"; they are too small to be tests at all. Yingshan's r = 0.77 is the strongest hint, it rests on 6 points, and Stella's leans the other way.

### Under deep KX

Qinwen only, 6 animals, 152 capillaries. The same model gives the same answer: no slope is clear. Bodyweight isn't tested here, for the reason above.

| Feature | Covariate | Light KX (4 animals) | Deep KX (6 animals) |
|---|---|---|---|
| Peak | per 1 µm baseline diameter | +1.0 (p = 0.40) | +0.6 (p = 0.73) |
| Peak | per 100 µm depth | +1.2 (p = 0.56) | −1.8 (p = 0.57) |
| Undershoot | per 1 µm baseline diameter | −0.8 (p = 0.19) | −0.4 (p = 0.40) |
| Undershoot | per 100 µm depth | +1.7 (p = 0.09) | +1.3 (p = 0.11) |

So these nulls are not specific to one anesthesia state.

## Methodology

**Every slope is a straight-line fit** of the feature against the covariate, in percentage points per unit. Capillaries are nested in animals, so the fit is a *mixed model*: it lets each animal have its own overall level, and so it doesn't count 30 capillaries from one mouse as 30 independent mice. The exact model formulas are in the [appendix](#model-formulas).

**Baseline diameter and depth belong to the vessel**, so they vary inside one animal. Their slopes come from a mixed model on the *within-animal* part of the covariate: each capillary is compared with the others in the same mouse. That way the slope cannot pick up differences between animals or between sessions.

**Bodyweight belongs to the animal** — one number per mouse. No amount of capillary data adds information about it, so it is tested over the animals (4, 6 and 6 points), with an exact permutation p-value.

**Whether the imagers share a slope** is tested by fitting all three together, with and without a separate slope per imager, and comparing the two fits (a likelihood-ratio test).

Fitted the naive way, with every capillary as an independent point, two results look significant. Both are artefacts:

- **Yingshan, peak vs. bodyweight: p = 0.003 became p = 0.10.** Fitting 41 capillaries against a number that only varies between 6 mice makes the model treat 41 points as independent evidence about 6. Over the animals, the relationship is r = 0.77 with 6 points: suggestive at best. The same trap will apply to age and sex when those become testable.
- **Stella, peak vs. bodyweight: p = 0.008 became p = 0.35,** for the same reason: 111 capillaries against the weights of 6 mice.

**Stella's depth slopes compare sessions, not neighbours.** Each of Stella's sessions is a single depth band, imaged on its own day, so a depth slope within a mouse is also a difference between days. Three of the 6 animals (130, 131, 736) were imaged at more than one depth and inform the peak slope; only one (131) informs the undershoot slope, so that slope says little. The [numbers file](../results/correlations_summary.txt) gives, for every slope, how many animals inform it.

## Caveats

- **4–6 animals per imager.** A real effect of the size expected would not be detectable, so the nulls here are untested relationships, not evidence of none.
- **Fitted naively, two results look significant.** Both are artefacts of counting capillaries as independent ([Methodology](#methodology)).
- **The undershoot is measured on selected sessions,** those that didn't end high, so it says nothing about how common an undershoot is ([Who the undershoot is measured on](#who-the-undershoot-is-measured-on)).
- **No correction for multiplicity** over the 22 tests ([model formulas](#model-formulas)). The only small p-values are those artefacts, so correcting would not change the conclusion.

## Questions

1. **Would Qinwen and Stella classify their vessels?** Qinwen has 24 of 537 vessels classified and Stella none. Without that, the artery/vein question can only ever be answered in Yingshan's animals.
2. **Can more animals be added?** The honest limit here is 4–6 per imager. Everything in this report would change character with 10–15.

Questions about the data behind this report (Yingshan's artery/vein flags, how depth is measured) are [questions 14–15 of the data overview](data_overview.md#questions).

## Appendix

### What is not in this report, and why

| Not here | Why |
|---|---|
| Onset, time of peak, time dilated, time to recover, time of undershoot | Need the stack interval. Yingshan has given it (30 s, 25 s on 25 Apr), so Yingshan's data can join Qinwen's in seconds; that is the next step. Stella's varies by session (30 to 45 s) and the exact values are still missing ([data overview, question 12](data_overview.md#questions)). |
| Age, sex, anesthesia | Barely vary inside one imager's animals, so they need pooled data: Qinwen's and Stella's animals are all female, Qinwen's span 74–99 days, Stella has only light KX. |
| Artery/vein side, branch order | Exist only in Yingshan's data (Qinwen 4% of vessels, Stella 0%); branch order on about 44 vessels in total. |
| Controls (no-CO2 sessions) | They have no response to correlate. They stay the yardstick for the undershoot, as in the [supplement](feature_definitions.md#undershoot-only-meaningful-against-controls). |

### Model formulas

Per imager, `feature ~ covariate + (1 | animal)` with the covariate centred within the animal (vessel-level covariates), or Spearman over per-animal medians with an exact permutation p-value (bodyweight). Shared-slope test: likelihood ratio between models with and without a covariate × imager interaction. Features in relative diameter, never z, as the [supplement](feature_definitions.md) sets out. The 18 per-imager tests and 4 shared-slope tests are reported without correction for multiplicity. The only small p-values are the artefacts explained under [Methodology](#methodology), so correcting would not change the conclusion.

### Terms explained

#### 1. Same-slope test

One test per row, over all three imagers. The null hypothesis is that they **share one slope**; the alternative is that each has its own (likelihood-ratio test between the two fits). A small p means at least one imager's slope differs, without saying which. A large p means no evidence that they differ, which with 4–6 animals per imager is not proof that they agree. The p next to each imager's slope tests something else: whether that slope is zero.
