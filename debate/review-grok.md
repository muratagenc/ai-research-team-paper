1. “ai-simworld's solar-cell world was calibrated against 21,535 measured modules”  
Wrong: 21,535 is the size of the NREL SAM CEC library, not the number of modules used in any check. The reported tests use 200 development modules, 498 hold-out modules, 500 NOCT modules, 298 mono-Si modules, then 396, 296, and 297 fresh modules.  
Fix: State the library size and the sample size of each check separately.

2. “Nothing in the world was fitted to these data.”  
Wrong: the Voc check says “For each module, ERE was solved so that the world's open-circuit voltage at 25 C equals the measured V_oc/N_s.” That is a per-module fit of ERE to the same measurements later used to score dVoc/dT.  
Fix: Say that ERE was set from each module’s measured Voc, and that only the remaining parameters were left unfitted.

3. “five checks passed and two failed” / “The record now holds 5 passes and 2 failures.”  
Wrong: the text names seven scored checks (Voc, NOCT, PTC, A, B, C, plus the detailed-balance sanity check if it is counted) and never lists a set that adds to five passes and two failures. Figure 3 then says “world v1 (top six), then checks A–C,” which is nine checks, not seven.  
Fix: List every pre-registered check, its sample, limit, and verdict, and make the pass/fail total match that list and the figure.

4. “The world keeps 91.7 % of its lab power at PTC conditions; 298 measured mono-Si modules keep 90.0 %; median error +1.8 points”  
Wrong: 91.7 − 90.0 = 1.7, not 1.8. At the printed precision the three numbers cannot all be right.  
Fix: Give unrounded medians, or round all three values consistently.

5. “The world is calibrated on averages, which is what a screening test of design ideas needs”  
Wrong: every calibration check uses crystalline-silicon modules. The later studies screen perovskite/silicon tandem designs. Average-module skill on c-Si does not show that the world can screen tandem design ideas. The Limits section later admits calibration “only against crystalline-silicon modules, not perovskite or tandem cells.”  
Fix: Restrict the calibration claim to c-Si module averages, and state that tandem screening was not calibrated.

6. Check C: “Per-module skill is again essentially nil (MAE 1.298 vs 1.306 for the constant predictor; r = 0.15).”  
Wrong: the supplied Check C record marks `"skill": true` while the MAE beats the constant predictor by 0.008. Check A is the same pattern (`"skill": true`, MAE 0.161 vs 0.169, r = 0.17). A PASS plus a skill flag overstates what those margins show.  
Fix: Report the constant-predictor comparison and r for every check, drop the skill flag unless a pre-registered skill rule is stated, and do not call a 0.008 MAE edge skill.

7. “The world's error on the baseline (|world - reported best|) is the calibration error e”  
Wrong: in the researcher2 study the reported baseline is 33.1 %, which the same section says “is not the record.” The error is therefore |world − reported baseline|, not |world − reported best|. The text also says the team chose baseline parameters “to reproduce the reported value,” so e = 0.02 points is a fit residual, not a calibration error. Using that e, 2e = 0.04, so the gain floor collapses to the 0.5-point minimum.  
Fix: Define e from an independent calibration residual, not from a baseline the team fitted, and do not call 33.1 % the reported best.

8. “Other changes from the v1 study: the state-of-the-art step is told to prefer the newest certified record”  
Wrong: the Limits section says the outdated-baseline problem was “fixed in researcher2 after the second study: the plan must now search for the newest certified record.” Section 2.3 describes researcher2 as already preferring the newest record, while the second study still selected 33.1 %.  
Fix: Describe the system as it ran in each study, and put later rule changes in a separate “after the study” note.

9. “The team's model reached 35.07 % for the candidate against 34.85 % for its baseline. The audit, run before anyone saw that number, blocked the run”  
Wrong: the pipeline says the audit judges the code “before it is run,” and the abstract says the audit ran “before any result was shown.” The narrative reports 35.07 % and 34.85 % and then says the audit blocked the run, so a reader cannot tell whether those efficiencies were computed, shown, or only reconstructed later. The named state of the art is also 34.9 %, not the 34.85 % baseline.  
Fix: State the order of audit, run, and disclosure, and use one baseline number or explain why 34.9 % and 34.85 % both appear.

10. “blocked a candidate that beat an outdated baseline only because one of its costs had been set to zero”  
Wrong: Section 4 gives three audit reasons: outdated baseline, a cost left at zero, and smaller physics problems (bottom-cell current above the allowed light window; top cell emitting to one side only). “Only because” drops two of those reasons. The report also never shows that the 0.22-point gain (35.07 − 34.85) came from the zero cost.  
Fix: List all audit reasons, and do not attribute the gain to the zero cost without a rerun that restores that cost.

11. “Round 2, after the team's fix, still found that candidate 5's config described a different mechanism from its name … and that candidate 3's config was identical to the baseline”  
Wrong: the supplied `world_test.json` audit text also rejects candidate 4, the only `BETTER_IN_WORLD` row: “Candidate 4 ere 0.0066 and sensitivity 0.0194 transfer a 1.79 eV single-junction CsF gain to a 1.67 eV TTA tandem; 0.0194 exceeds Li champion absolute ERE.” It also flags candidate 2’s ERE as “a chosen x2 with no within-study control Voc.” The report’s audit summary omits both, then discusses candidate 4 as if the remaining objections were only the outdated baseline and the failed audit as a whole.  
Fix: Quote every Round 2 finding that affects a scored candidate, including candidates 2 and 4.

12. Table row: “3 | Mobile-ion reduction + band-gap/thickness/current co-optimisation | 33.08 | +0.00 | NO_EVIDENCE”  
Wrong: the audit says candidate 3 “must remain NOT_TESTED rather than a scored 0 pp result,” and the report itself says it “should be reported as not tested rather than as a zero gain.” The table still scores it as +0.00 and `NO_EVIDENCE`. The study hash is also `91f3d39dc5a761e2`, while the supplied v1.2 calibration record has `"world_hash": "9153454f0a25e579"`. Section 2.2 says every result states the world’s code hash and calibration record, but the report never shows that the study world is the world that passed Check C.  
Fix: Mark candidate 3 `NOT_TESTED` in the table, and print the calibration hashes next to the study hash or explain why they differ.
