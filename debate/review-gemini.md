1. **Abstract — wrong sample size claim**
   - Quote: `"ai-simworld's solar-cell world was calibrated against 21,535 measured modules with pass rules committed to git before each comparison:"`
   - Problem: 21,535 is the size of the NREL SAM CEC library, not the number of modules used in calibration. Summing Section 3 gives 2,485 module-evaluations including the 200-module dev look (2,285 in pre-registered checks: 498 + 500 + 298 + 396 + 296 + 297), about 11% of the library, and fewer unique modules if any sets overlap.
   - Fix: `"ai-simworld's solar-cell world was calibrated against samples of 296-500 measured modules per check (2,285 pre-registered module-evaluations drawn from a 21,535-module library), with pass rules committed to git before each comparison:"`

2. **Section 5 vs. calibration data — mismatched `world_hash`**
   - Quote: `"The world (solar.cell v1.2, code hash 91f3d39dc5a761e2) gave 33.08 % for the baseline against the reported 33.1 %, an error of 0.02 points."`
   - Problem: The attached calibration JSONs record `"world_hash": "dac2e30f719a9edc"` for Checks A and B (`v1.1`) and `"world_hash": "9153454f0a25e579"` for Check C (`v1.2`). Neither matches `91f3d39dc5a761e2`. Also, the report never states whether Check A and NOCT were unaffected by—or re-run after—the `v1.2` change.
   - Fix: Explain the discrepancy between `9153454f0a25e579` and `91f3d39dc5a761e2` (e.g., whether a non-physics change altered the hash, or re-run calibration on `91f3d39dc5a761e2`) and note which earlier checks apply unchanged to `v1.2`.

3. **Section 5 — omits audit failures directly invalidating Candidate 4 and Candidate 2**
   - Quote: `"Round 2, after the team's fix, still found that candidate 5's config described a different mechanism from its name and reduced parasitic absorption across the whole spectrum, although the mechanism only affects blue light, and that candidate 3's config was identical to the baseline because its mechanism (mobile ions) cannot be expressed in the world, so it should be reported as not tested rather than as a zero gain."`
   - Problem: This omits key findings in `world_test.json`'s `why` field—most importantly that Candidate 4 (the only candidate clearing the 0.5 pp floor, at +0.53 pp) transferred a 1.79 eV single-junction CsF ERE gain to a 1.67 eV TTA tandem, with sensitivity `0.0194` exceeding Li's champion absolute ERE. It also omits Candidate 2's unsourced `x2` ERE multiplier and abstract-only verification (`CSPV` abstract, not the `EES` PDF), plus Candidate 5's wrong `ere 0.001` (encoding Huang's residual ALD `Voc` loss) and unsourced `r_s 3.1` magnitude. As written, the text wrongly suggests Candidate 4's +0.53 pp gain only failed due to the outdated baseline and the overall audit failure.
   - Fix: Summarize all Round 2 objections in `world_test.json`, explicitly noting the invalid ERE transfer in Candidate 4, the unsourced `x2` ERE / abstract-only numbers in Candidate 2, and the `ere` and `r_s` issues in Candidate 5.

4. **Abstract — unsupported causal claim about the v1 candidate**
   - Quote: `"In the first study, an audit run before any result was shown blocked a candidate that beat an outdated baseline only because one of its costs had been set to zero."`
   - Problem: Section 4 never reports a rerun with nonzero series resistance, current loss, or spread showing that the +0.22 pp gain (35.07 % vs. 34.85 %) disappears once those costs are added. "Only because" is unsupported by the report.
   - Fix: Change to `"blocked a candidate that beat an outdated baseline while leaving at least one of its costs (series resistance, current loss, spread) at zero"`—or report the counterfactual rerun.

5. **Figure 3 caption vs. Section 3 — inconsistent check count**
   - Quote: `"All pre-registered checks as error divided by its limit (below 1 passes), in the order they were run: world v1 (top six), then checks A-C on fresh samples."`
   - Problem: Six checks for v1 plus A–C equals 9 checks, contradicting the text's `"5 passes and 2 failures"` (7 checks: detailed-balance sanity check, `Voc` hold-out, NOCT, PTC/STC v1, plus A, B, and C). If a single check contributes two plotted ratios (e.g., median error and relative MAE) or includes a dev run, the caption does not say so.
   - Fix: Clarify why six bars/rows appear for v1 (name the extra items or split metrics) and explicitly reconcile that count with `"5 passes and 2 failures"`.

6. **Section 3 — overclaim on what a screening test needs**
   - Quote: `"The world is calibrated on averages, which is what a screening test of design ideas needs, but it cannot rank individual commercial modules."`
   - Problem: Screening design ideas requires *differential/ranking* sensitivity to design perturbations, not merely matching the average crystalline-silicon module. The model shows near-zero or negative per-module correlation (`r = -0.29`, `0.17`, `0.15`) and has no calibration against perovskite or tandem device perturbations at all.
   - Fix: Replace with `"The world matches typical crystalline-silicon averages, which is a minimum sanity check, but it has essentially no demonstrated skill at ranking individual modules and has not been validated on differential changes in perovskite or tandem devices."`

7. **Section 3 — Check C confound and missing pre-registered limits**
   - Quote: `"*v1.2: that light now heats the module.* Check C (297 further fresh modules, front reflection 0.05 as in the NOCT check): world 90.4 % vs 89.9 %, median error +0.45 points, MAE 1.30: PASS."`
   - Problem: (a) Mentioning `front reflection 0.05` only on Check C makes it unclear whether this parameter was changed between Check B and Check C (confounding the `v1.2` heat-balance fix) or held fixed throughout; similarly, Check C does not state whether per-module `Rs` from the data (introduced in Check B) was kept. (b) Numeric pass/fail limits are missing for Checks A, B, and C, and the text does not state whether the `"skill": true/false` field in the JSONs was part of the pre-registered pass rules or added post-hoc.
   - Fix: State explicitly whether `front reflection` and `Rs` inputs were identical between Checks B and C (if not, separate the two effects), print the pre-registered pass/fail limits for Checks A, B, and C, and clarify whether `"skill"` was pre-registered or post-hoc.

8. **Section 3 — `"skill": true` / "beats the constant predictor" reported without uncertainty**
   - Quote: `"The world now beats the constant predictor, but only barely (MAE 0.161 vs 0.169 mV/K; r = 0.17)."` and `"Per-module skill is again essentially nil (MAE 1.298 vs 1.306 for the constant predictor; r = 0.15)."`
   - Problem: Differences of 0.008 mV/K (`n = 396`) and 0.008 percentage points (`n = 297`) are reported with no confidence interval or paired statistical test, yet the calibration JSONs record `"skill": true` for both checks.
   - Fix: Add a paired confidence interval or test (e.g., bootstrap CI on `MAE_world - MAE_constant`), or report skill as inconclusive/indistinguishable from zero rather than `"beats the constant predictor"` / `"skill": true`.

9. **Section 2.3 vs. Section 5 — calling fitted baseline residual the "calibration error `e`"**
   - Quote: `"The world's error on the baseline (|world - reported best|) is the calibration error e, and a candidate counts as better only if its gain exceeds max(2e, 0.5 percentage points)."`
   - Problem: Section 5 acknowledges that the team chose the baseline parameters to reproduce the reported 33.1 % device, so baseline agreement `"shows the world can represent that device, not that it predicts it."` That means `e` can be tuned arbitrarily close to 0 (here 0.02 pp), collapsing `max(2e, 0.5 pp)` to the 0.5 pp floor regardless of the model's real predictive error on tandems.
   - Fix: Stop calling `|world - reported best|` a `"calibration error"`; call it the baseline-fit residual, and acknowledge that `max(2e, 0.5 pp)` only guards against a failed fit—not against model error on uncalibrated device classes.

10. **Section 5 & Abstract — claiming "every cost stated" and scoring Candidate 3 as 0.00 pp**
    - Quote: `"The team wrote one world config for the baseline and one for each candidate, with every cost stated."` (and Abstract: `"every one of five candidates was run in the calibrated world;"`)
    - Problem: Directly contradicted by the audit below it: Candidate 5 lacked a sourced magnitude for `r_s` and modeled the wrong mechanism/loss, Candidate 2 used an arbitrary `x2` ERE, and Candidate 3's config was identical to the baseline—so it was not genuinely tested (and `world_test.json` still labels all five rows `"problems": []` and Candidate 3 `"gain": 0.0, "verdict": "NO_EVIDENCE"` instead of `NOT_TESTED`).
    - Fix: Change to `"with every cost intended to be stated"` (noting that the audit found missing/unsourced costs in several configs), note in the Abstract that one of the five configs was identical to the baseline and therefore untestable, and note that the automated `problems: []` / `NO_EVIDENCE` output for Candidate 3 has not yet been updated to `NOT_TESTED`.

11. **Section 2.2 vs. Section 3 — Varshni timeline and "Nothing in the world was fitted" overstatement**
    - Quote: `"Nothing in the world was fitted to these data."`
    - Problem: (a) Section 2.2 lists Varshni band-gap shrinkage as part of `solar.cell` v1, whereas Section 3 says Varshni was added after inspecting 200 development modules from this dataset (reducing error from 22.2 % to 12.8 %). (b) Even without numerical parameter fitting, adding physics equations, fixing a bug after Check B, and possibly choosing `front reflection = 0.05` were motivated by looking at errors on this library.
    - Fix: Distinguish initial `v1` from post-dev-look `v1` in Section 2.2, and revise the quote to `"No numerical parameters were fitted to these data, though missing physics and a heat-balance bug were identified by inspecting earlier samples before re-testing on fresh hold-out modules."`

12. **Section 4 — unclear sentence on brainstormed ideas**
    - Quote: `"brainstormed 12 ranked ideas (which v1 could not yet read; it asked again in normal debate mode) and proposed 5 candidates."`
    - Problem: Unclear what `"could not yet read"` means (a parsing bug, missing pipeline handoff, or prompt schema?), and what `"it asked again"` refers to (the orchestrator re-prompted the team?).
    - Fix: Rewrite plainly, e.g., `"brainstormed 12 ranked ideas, but a pipeline limitation prevented v1 from passing those ideas into the candidate step; it therefore re-ran the request in standard debate mode and proposed 5 candidates."`
