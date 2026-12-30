# An audited AI research team with a calibrated simulated world: a solar-cell case study, and what the checks caught

Murat A. Genc; Claude (Anthropic, Claude Opus 5.5, claude-opus-5-5); Grok (xAI, Grok 4.7, grok-4.7); Gemini (Google, Gemini helium-high, gemini-helium-high). Technical report v0.1, 2026-12-30.

## Abstract

We built two open-source research orchestrators, researcher and researcher2, around a multi-vendor language-model team, and ai-simworld, a library of simulated worlds whose physics belongs to code rather than to the team. We gave them one real goal: find a solar-cell design that beats the best reported efficiency. ai-simworld's solar-cell world was checked against samples of 296 to 500 crystalline-silicon modules per check, drawn from a public library of 21,535 measured modules, with pass rules committed to git before each comparison: four pre-registered checks passed and two failed, one failure exposed a heat-balance bug, and a post-hoc look showed that the world matches the average module but has almost no skill on individual modules. In the first study, an audit run before any result was shown blocked a candidate that beat an outdated baseline while one of its costs was left at zero, among other problems. In the second, the five candidates were run in the world (one could not be expressed in it and is reported as not tested); one cleared the gain floor by 0.03 points, but the audit failed after the fix round, with objections to that candidate's own settings, and the baseline was again not the current certified record (33.1 % used, 35.0-35.5 % reported). We claim no new solar cell. The contribution is a method in which every candidate, cost and failure is recorded and checkable, and a list of the specific kinds of optimism it caught.

## 1. Introduction

Language-model "AI scientist" systems can now read literature, propose hypotheses and write code to test them [1, 2]. The weak point is the test. When the same models that propose an idea also write the simulation that judges it, an optimistic result is easy to produce and hard to see: a gain can come from a parameter left at zero, from an outdated baseline, or from physics the model quietly leaves out. We built two open-source tools around that problem and report what they did on one real goal: find a solar-cell design that beats the best reported power conversion efficiency.

- **researcher** (v1) and **researcher2** (v2) are research orchestrators. A multi-vendor debate team (dtv8 [3]) plans, reads recent literature, brainstorms and ranks candidates; code checks citations, novelty and every number in the report; an independent audit judges the test before any result is shown.
- **ai-simworld** is a library of simulated worlds whose physics is owned by code, not by the team. Every result is checked against conservation laws, and every world is calibrated against real measurements with pass/fail rules committed to git before the comparison is run.

All code, data and run folders are public under the MIT license: [researcher](https://github.com/muratagenc/researcher), [researcher2](https://github.com/muratagenc/researcher2), [ai-simworld](https://github.com/muratagenc/ai-simworld), [research-results](https://github.com/muratagenc/research-results), [dtv8](https://github.com/muratagenc/dtv8).

This report does not claim a new solar cell. Its findings are about the method: what an audited pipeline and a calibrated world catch, and where they still fall short.

### 1.1 What others are working on

*Solar cells.* The perovskite/silicon tandem is the fastest-moving class. The certified record rose from 34.85 % (Version 66 of the efficiency tables [9]) to 35.0 % (Version 67 [11]) and, by company announcement, to 35.5 % (LONGi, certified by ESTI, July 2026 [12]); we have not seen that last value in a published table yet. Industry has moved from record cells toward durability, bankability and full-size modules (for example tandem modules near 27-29 % and degradation below 1 % per year, as claimed by makers [13]), while crystalline silicon itself is pushing back-contact designs toward 28 % and TOPCon dominates production [13]. All-perovskite tandems have a certified value of about 29.2 % (early 2026 [14]); perovskite/organic and perovskite/CIGS tandems are near 27-28 %. Most numbers in this paragraph come from announcements and news reports, not from the tables, which is exactly why the state-of-the-art step needs the tables.

*AI for solar research.* Two lines of work are active. Self-driving laboratories combine robotic fabrication, characterization and Bayesian optimization; recent reviews find them strong at process optimization and reproducible manufacturing windows, and question whether they produce conceptual breakthroughs [15, 16]. LLM agents are newer: OSCAgent designs organic solar-cell acceptor molecules in a multi-agent loop and reports better predicted performance than baselines [17], and TeLLAgent separates planning from tool execution and validated one AI-designed molecule experimentally at 16.4 % [18]. In these systems the test is either a real experiment or a learned property predictor. Our work sits between: a physics simulation that the proposing models cannot change, calibrated against real measurements, with every candidate and every failure reported.

## 2. Systems

### 2.1 researcher v1

One study is a fixed pipeline: plan, search (OpenAlex and arXiv, last 3 years, at most 40 sources, abstracts only), state of the art (the team names the best reported value; code checks that the number appears in the cited abstract), candidates (up to 5, ranked), novelty (code searches for prior work on the top candidate), test model (the team writes a small Python model with one `evaluate(params, seed)` for baseline and candidate), audit (a separate team call judges the code and parameters before it is run), sandboxed run without network, and a verdict decided by code. Every step is saved; a run can be resumed.

### 2.2 ai-simworld

The first world, `solar.cell` v1, models a single-junction or two-terminal tandem cell under the ASTM G173 AM1.5G spectrum [4] (via pvlib [5]): detailed balance [6] with a radiative dark current divided by the external radiative efficiency (ERE) [7], so non-radiative loss lowers the open-circuit voltage by (kT/q) ln(1/ERE); band-gap shrinkage with temperature (Varshni form [8] for silicon); explicit reflectance, parasitic absorption, series and shunt resistance; a top cell that passes the light it does not absorb to the cell below; and a steady-state heat balance (convection with a wind correlation, radiation from both faces) solved together with the electrical output for NOCT and outdoor conditions.

Three rules make it a test rather than a second opinion. (1) The config is schema-locked: only listed parameters, inside physical ranges; an unknown key such as `gain` is refused. (2) Every result carries an energy ledger (incident = reflected + parasitic + transmitted + electrical + heat), checked by a universal law checker (finite values, SI units, T >= 0 K, fractions in [0, 1], closed-system energy balance, atom and charge balance where species are listed, efficiency bounds only when their assumptions are declared). (3) Every result states the world's code hash, its calibration record (passes and failures) and what it leaves out.

### 2.3 researcher2

researcher2 keeps v1's pipeline and changes the test. The team brainstorms freely first (dtv8 brainstorm mode; every idea is kept and listed in the report). It then writes one ai-simworld config for the baseline and one for every candidate, with every cost of a change set explicitly and justified. An audit judges the configs without seeing any result; after a problem the team gets one fix round. The world's residual on the baseline, e = |world - reported baseline|, guards against a failed fit, and a candidate counts as better only if its gain exceeds max(2e, 0.5 percentage points). Because the team chooses the baseline parameters to reproduce the reported value, e is a fit residual, not a measure of the world's predictive error on that device class. Other changes from the v1 study, as run: the state-of-the-art step is told to prefer the newest certified record, and the novelty search uses several narrow term-pair queries instead of one long query. (After the second study, the plan step was also required to search for the newest certified record; see Section 5.)

## 3. Calibrating the world against measurements

Before comparing, we wrote each pass rule into a JSON file and committed it to git; the commit time is the registration time. Data: the NREL SAM CEC module library (2019-03-05, shipped with pvlib), which lists measured values for 21,535 modules. No numerical parameter of the world was fitted to these data, with one exception per module: in the Voc checks, each module's non-radiative loss (ERE) was set from its own measured Voc, and only the temperature behaviour was predicted. Missing physics (band-gap shrinkage, the silicon dark current) and a heat-balance bug were found by looking at earlier samples; every such change was then tested on fresh modules.

![Figure 1. The world's single-junction limit under AM1.5G (ERE = 1, 25 C, 0.05 eV grid). The two near-equal maxima around 1.15 and 1.35 eV come from atmospheric absorption bands in the spectrum.](figures/fig1-sq-limit.svg)

- **Detailed-balance limit (sanity check).** The world gives 33.77 % at 1.34 eV under AM1.5G; the literature value is about 33.7 % near 1.34 eV.
- **Voc temperature coefficient of c-Si cells.** For each module, ERE was solved so that the world's open-circuit voltage at 25 C equals the measured V_oc/N_s; the world then predicts dVoc/dT. A first look at 200 development modules gave a 22.2 % relative error; the cause was missing physics (the band gap shrinks with temperature), not a parameter, and adding the Varshni law brought it to 12.8 %. The pre-registered hold-out test then used 500 other modules (498 usable): median error +0.13 mV/K, relative MAE 10.7 %, inside the limits (0.30 mV/K, 15 %): PASS.
- **Module operating temperature (NOCT).** With no development look at all, the heat balance gives 45.3 C; 500 measured modules have a median of 46.2 C (5th-95th percentile 43.8-49.9 C); MAE 1.6 C (limit 4 C): PASS.
- **Field power relative to lab power (PTC/STC).** The world keeps 91.7 % of its lab power at PTC conditions; 298 measured mono-Si modules keep 90.0 %; median per-module error +1.78 points (limit 1.5; the median of the differences, not the difference of the medians): FAIL. The world is too optimistic about heat losses, in the same direction as the small bias in the Voc check.

![Figure 2. Voc temperature coefficient per cell: measured vs world for 498 hold-out modules.](figures/fig2-tempco.svg)

![Figure 3. Each pre-registered check's metrics as error divided by its limit (below 1 passes), in the order run: world v1 (Voc, NOCT, PTC; two metrics each), then checks A-C on fresh samples (B fails on its median alone).](figures/fig3-calibration.svg)

**A post-hoc finding that the pre-registered rule missed.** Figure 2 shows that the Voc check passed on the average, not module by module. The correlation between measured and world values is r = -0.29, the world's spread (0.134 mV/K) is about half the measured spread (0.245 mV/K), and its MAE (0.220 mV/K) is worse than simply predicting the measured median for every module (0.183 mV/K). The world reproduces a typical silicon module; it has no skill at telling modules apart, because its only per-module input is Voc while real differences come from wafer quality, passivation and the Auger/SRH balance it does not model. We kept the PASS as registered and record this limit next to it; future rules will also have to beat the constant-median baseline.

**Fixing the world, and testing the fixes on modules it had never seen.** Each fix below is standard physics or a bug fix, not a fitted parameter, and each was tested on a fresh sample with a pass rule committed before the run; failures stay on record.

- *v1.1: silicon dark current.* The non-radiative part of silicon's dark current now scales like the intrinsic carrier density squared, T^3 exp(-Eg(T)/kT), as in a diffusion-limited diode. Check A (396 fresh modules; limits 0.30 mV/K median error, 15 % relative MAE): median error -0.04 mV/K, relative MAE 7.9 %: PASS. Its MAE is 0.161 vs 0.169 mV/K for the constant predictor (r = 0.17), a margin within noise (no confidence interval computed), so we do not claim per-module skill.
- *Check B (v1.1, with each module's series resistance from the data; limits 1.5 points median error, 2.0 MAE), 296 fresh modules:* world 92.8 % vs measured 89.9 %, error +2.85 points: FAIL. Looking for the cause found a bug: light that passed through every junction left the module, while in a real module the encapsulant and backsheet absorb it and it heats the cell.
- *v1.2: that light now heats the module.* Check C (297 further fresh modules, same limits; per-module series resistance kept, and front reflection set to 0.05 as in the NOCT check, a second change from Check B that was pre-registered with it): world 90.4 % vs 89.9 %, median error +0.45 points, MAE 1.30: PASS. Per-module skill is again essentially nil (MAE 1.298 vs 1.306 for the constant predictor, r = 0.15; the JSON field "skill" records only that 1.298 < 1.306).

The record now holds six pre-registered checks, four passes and two failures (plus the detailed-balance sanity check). The world matches typical crystalline-silicon averages, which is a minimum sanity check; it has no demonstrated skill at ranking individual modules and has not been validated on changes to perovskite or tandem devices, which is what the studies below screen.

## 4. The v1 study: the audit stopped an over-optimistic result

Goal: "Find a new high-efficiency solar cell material or device structure, based on the latest published research (2023-2026), that could beat today's best reported power conversion efficiency for its class; test the top candidate with a small physical simulation model." The team read 40 abstracts, named a monolithic perovskite/silicon tandem at 34.9 % (34.85 % in the efficiency tables) as the best reported value (verified in the cited abstracts), brainstormed 12 ranked ideas (v1 had no step that passed them on, so it asked for candidates again in normal debate mode) and proposed 5 candidates. The top one was a chlorine-enriched wider-gap "skin" at both contacts of the perovskite top cell, meant to reduce interface recombination. The novelty search found no close match, but that search joined all terms into one long query and returned nothing at all, so the label carries little weight.

While writing its model, the team reported 35.07 % for the candidate against 34.85 % for its baseline; those are the team's own numbers. The audit judged the code and parameters without them and blocked the sandboxed run (verdict AUDIT_FAILED), so the model was never run by the pipeline. The audit's reasons:

- **Outdated baseline.** The parameters reproduced the 34.85 % cell from Solar cell efficiency tables Version 66 [9]; the audit reported a newer certified 35.5 % cell; Version 67 of the tables lists 35.0 % [11], and the 35.5 % value matches LONGi's ESTI-certified announcement of July 2026 [12]. The candidate would beat the old record, not the current one.
- **A cost left at zero.** The skin was given no series resistance, no current loss and no spread, and was applied to both contacts although a surface chlorine treatment mainly reaches one.
- **Smaller physics problems.** The bottom cell's current exceeded the light window the model let it have, and the top cell emitted to one side only.

![Figure 4. What each study tried: sources read, ideas brainstormed, candidates proposed, candidates tested, candidates that passed.](figures/fig4-funnel.svg)

## 5. The researcher2 study in ai-simworld

Goal: "Find a new high-efficiency solar cell material or device structure, based on the latest published research (2023-2026), that could beat today's best reported power conversion efficiency for its class; test the candidates in the ai-simworld simulated solar-cell world." The team was dtv8 in brainstorm-then-debate mode; its messages were in English (the D8 compact language [3] was switched off in this run). Answers from opus, sonnet, haiku, grok, grok-4.6, gemini, gemini-hydrogen, gemini-carbon and qwen appear in the transcripts.

**Literature and ideas.** The team read 40 abstracts, brainstormed 12 ideas (all kept in the run folder) and proposed 5 candidates, all changes to one perovskite/silicon tandem. The state-of-the-art step chose 33.1 % (a 1.67 eV inverted perovskite top cell on textured silicon heterojunction, Science Advances 2026); the number was verified in the cited abstract. It is not the record: the certified best was 35.0 % in Version 67 of the tables [11] and 35.5 % by announcement [12]. The search had not retrieved the record tables. The novelty search, now with narrow term-pair queries, found no close prior work for the top candidate within the searched sources.

**World test.** The team wrote one world config for the baseline and one for each candidate, and was required to state every cost (the audit later found some missing or unsourced). The world (solar.cell v1.2, code hash 91f3d39dc5a761e2) gave 33.08 % for the baseline against the reported 33.1 %, a residual of 0.02 points. (The hash differs from the one recorded at Check C, 9153454f0a25e579, because only the calibration text and version string in the same file changed after that check; the physics code is identical.) That agreement is weak evidence: the team chose the baseline parameters (non-radiative loss, resistances, absorption) to reproduce the reported value, so it shows the world can represent that device, not that it predicts it. The gain floor was therefore the minimum, 0.5 points.

| # | Candidate | World efficiency (%) | Gain (points) | Row verdict |
|---|---|---|---|---|
| 1 | HTL201:TTA co-assembled hole-selective monolayer | 33.38 | +0.30 | NO_EVIDENCE |
| 2 | Na[B(C2O4)F2] (oxalatoborate) bulk additive | 33.42 | +0.34 | NO_EVIDENCE |
| 3 | Mobile-ion reduction + band-gap/thickness/current co-optimisation | (33.08, config = baseline) | n/a | NOT TESTED (not expressible) |
| 4 | Br-rich halide surface skin at the perovskite/C60 contact | 33.61 | +0.53 | BETTER_IN_WORLD |
| 5 | Dipolar n-interlayer replacing most of the C60, plasma-free SnOx | 33.04 | -0.04 | NO_EVIDENCE |

**Audit.** The audit judged the configs without seeing these numbers, twice. Round 1 found, among other problems, that the baseline was not the best reported device; the configs' own sources cited certified 34.58 % and 34.28 % cells. Round 2, after the team's fix, objected to the settings of three scored candidates. Candidate 4 (the only one above the floor) took its non-radiative-loss improvement from a 1.79 eV single-junction study and applied it to a 1.67 eV tandem top cell; candidate 2 doubled its ERE with no within-study control. It also found that candidate 5's config described a different mechanism from its name and reduced parasitic absorption across the whole spectrum, although the mechanism only affects blue light, and that candidate 3's config was identical to the baseline because its mechanism (mobile ions) cannot be expressed in the world, so it should be reported as not tested rather than as a zero gain. Verdict: **AUDIT_FAILED**. Candidate 4 (a bromine-rich surface skin) cleared the floor by 0.03 points in the world, but it does not count: the audit rejected the very parameter that produced its gain, its baseline is outdated by about two points, and the world is not calibrated for perovskite or tandem changes.

![Figure 5. researcher2: every candidate in ai-simworld (world baseline dashed blue, reported baseline dotted orange).](figures/fig5-world-candidates.svg)

## 6. Discussion

**What the checks caught.** In one night of runs, independent checks and two reviewers caught several kinds of optimism: an outdated baseline and a zero-cost candidate (v1 audit), a world that is too optimistic about heat losses (pre-registered PTC checks, which also exposed a heat-balance bug), and a world that matches the average module but not individual ones (post-hoc look at the data behind a PASS), and configs that describe a different mechanism from the one named, or none at all (v2 audit). None of these would show up in a headline efficiency number. The common thread is to decide what counts as success before seeing the result, and then to look at the data behind each verdict anyway.

**Limits.** Abstract-level reading only; one goal, one night, one team configuration; the state-of-the-art step can only pick a record that its search retrieved, and both studies started from an outdated baseline (fixed in researcher2 after the second study: the plan must now search for the newest certified record); the baseline config is fitted to the reported value, so baseline agreement is not a calibration; the solar world leaves out drift-diffusion and transport barriers, photon recycling and luminescent coupling, Urbach tails, Auger/SRH-specific temperature behaviour and degradation; the world is calibrated on averages only (5 passes, 2 failures on record, almost no per-module skill), and only against crystalline-silicon modules, not perovskite or tandem cells; model results are simulation results, not measurements.

**Next.** Add a certified-record lookup (efficiency tables) to the state-of-the-art step; calibrate perovskite and tandem behaviour against published J-V data; require calibration rules to beat simple baselines.

## Author contributions and credits

Murat A. Genc set the goals and the rules (open source, calibration against real measurements, every idea kept) and made the release decisions. Claude (Opus 5.5) wrote the code of researcher, researcher2 and ai-simworld, ran the calibration and wrote this report. Grok and Gemini reviewed the design of both tools and this report. The dtv8 team members whose answers are in the run folders are listed in each study's manifest and transcripts.

## References

1. C. Lu, C. Lu, R. T. Lange, J. Foerster, J. Clune, D. Ha. The AI Scientist: Towards fully automated open-ended scientific discovery. arXiv:2408.06292 (2024).
2. D. A. Boiko, R. MacKnight, B. Kline, G. Gomes. Autonomous chemical research with large language models. Nature 624, 570-578 (2023).
3. M. A. Genc et al. dtv8 pilot study, technical report v0.1. Zenodo, doi:10.5281/zenodo.25737157 (2026).
4. ASTM G173-03, Standard Tables for Reference Solar Spectral Irradiances: Direct Normal and Hemispherical on 37 deg Tilted Surface.
5. W. F. Holmgren, C. W. Hansen, M. A. Mikofski. pvlib python: a python package for modeling solar energy systems. J. Open Source Softw. 3(29), 884 (2018).
6. W. Shockley, H. J. Queisser. Detailed balance limit of efficiency of p-n junction solar cells. J. Appl. Phys. 32, 510-519 (1961).
7. U. Rau. Reciprocity relation between photovoltaic quantum efficiency and electroluminescent emission of solar cells. Phys. Rev. B 76, 085303 (2007).
8. Y. P. Varshni. Temperature dependence of the energy gap in semiconductors. Physica 34, 149-154 (1967).
9. M. A. Green et al. Solar cell efficiency tables (Version 66). Prog. Photovolt. 33, 795-810 (2025), doi:10.1002/pip.3919 (as cited by the team's audit).
10. NREL System Advisor Model, CEC module library, 2019-03-05 (distributed with pvlib 0.16.2).
11. M. A. Green et al. Solar cell efficiency tables (Version 67). Prog. Photovolt. 34(4) (2026), doi:10.1002/pip.70068.
12. LONGi. 35.5 %: LONGi once again breaks world record for crystalline silicon-perovskite tandem solar cell efficiency. Company announcement, July 2026. https://www.longi.com/en/news/crystalline-silicon-perovskite-tandem-solar-cell-new-world-efficiency-2026/
13. pv magazine. Beyond silicon's ceiling: the acceleration of perovskite solar. 26 November 2026. https://www.pv-magazine.com/2026/11/26/beyond-silicons-ceiling-the-acceleration-of-perovskite-solar/
14. Chinese Academy of Sciences. Research news, 25 March 2026 (all-perovskite tandem, certified 29.22 %). https://english.cas.cn/newsroom/research-news/202603/t20260325_1153768.shtml
15. From high-efficiency devices to reproducible manufacturing: self-driving laboratories are reshaping perovskite photovoltaics. ACS Energy Lett. (2026), doi:10.1021/acsenergylett.6c01391.
16. Chen et al. Smart exploration of perovskite photovoltaics: from AI driven discovery to autonomous laboratories. Adv. Energy Mater. (2026), doi:10.1002/aenm.202506803.
17. OSCAgent: accelerating the discovery of organic solar cells with LLM agents. arXiv:2602.04510 (2026).
18. TeLLAgent: a dual-agent framework for reliable scientific discovery with tool-enhanced LLMs. Chem. Sci. (2026), doi:10.1039/d5sc09883a.
