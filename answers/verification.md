# Final verification record

Refinement completed on 8 December 2026. Submission: `main.pdf`. Editable entry point: `main.tex`.

## Coverage and preservation

- [x] All ten subquestions were compared directly with rendered original pages 2-7 and the printed mark allocations. The two audited references remain clarification only.
- [x] Unit 14's actual notebook and slides were rechecked. The column-vector solver remains undamped Newton with the taught forward-difference Jacobian and previous-time-step initial guess. Its absolute residual test is unchanged.
- [x] Unit 20's actual assembly was rechecked. Its names and nested loops are preserved, including LIL assembly and CSC conversion. The flattened indexing remains k=i*n+j.
- [x] Unit 18's quadrature discrepancy remains explicit. Units 26, 27 and 29 support the chosen residual convention and CG implementation. The absolute tolerance remains rtol=0, atol=1e-6.
- [x] The separate 101-node experiment for h=0.01 is retained.
- [x] All four original files match both the recorded SHA-256 hashes and Git HEAD byte-for-byte. `../results/clean_checkout_check.json` records this check.
- [x] The three numerical solver modules are byte-identical to Git HEAD. The runner changes concern plotting and saved metadata. Its numerical calls and settings are preserved.

## Numerical outputs

The final results below were inserted into this record from the saved JSON output, rather than transcribed independently.

| Run | Newton updates | Outcome | Numerical speed |
|---|---:|---|---:|
| up100 | 301 | Converged | 0.459333006 |
| up101 | 301 | Converged | 0.459678332 |
| down100 | 301 | Converged | 0.549213077 |
| down_low | 10 | Failed at step 1 | Unavailable |
| up_low | 305 | Converged | 0.372317967 |

CG takes 54, 77 and 84 updates for the prescribed decreasing horizontal conductivities. The exact values and residuals are in `../results/summary.json`.

- [x] Experiments and figures were regenerated in a fresh process from an exported Git checkout that contained no ignored build files or virtual environment.
- [x] Every accepted Burgers time step was substituted into its discrete residual and checked against the original tolerance. Its boundary values remain correct.
- [x] The analytical Jacobians were checked by independent central differences. The largest relative error was 1.286038e-10.
- [x] Analytical-Jacobian reruns preserve the successful update counts. The largest stored-history difference was 2.882993e-10.
- [x] The independent polynomial stencil check passed. Its largest discrepancy was 1.942890e-14.
- [x] Each interior diffusion matrix passed symmetry and positive-definiteness checks. Direct solution was used only for independent comparison; the largest CG nodal difference was 4.184435e-09.
- [x] The original source-inclusion and boundary checks passed. Moving the repeated residual assignment outside the source loop gives the same final residual.
- [x] The common sine eigenbasis was checked against every matrix, with largest relative error 1.403481e-14. Source projections remain fixed. The computed condition numbers agree with the analytical expression to the validation tolerance.

Every original mathematical validation threshold is retained in `../src/validate.py`. The new spectral checks supplement those tests. Full measured values are in `../results/validation.json`.

## Reproducibility and generated values

- [x] Experimental values in the report are generated through `../src/report_numbers.py`. This includes failed Newton residuals and measured validation errors. Redundant update-distribution prose was removed.
- [x] `check_report.py` no longer contains fixed experimental mantissas. It recomputes the expected macros from current saved outputs and checks all displayed values in the compiled PDF.
- [x] Saved experiment and figure hashes match `../results/experiment_artifacts.json`.
- [x] Deliberately stale generated-number and figure files were rejected by the checker in targeted negative checks. The exact original bytes were then restored and the final artifacts passed again. See `../results/checker_regressions.json`.
- [x] The full mathematical validation and report checks passed under both recorded library stacks. Successful histories and iteration counts agree. The measured cross-environment history differences are in `../results/reproducibility_checks.json`.

The tested environments were:

| Python | NumPy | SciPy | Matplotlib |
|---|---|---|---|
| 3.15.2 | 2.5.5 | 1.18.1 | 3.11.2 |
| 3.13.14 | 2.2.6 | 1.15.3 | 3.10.3 |

The unstable diagnostic residuals happened to agree in these local tests. This does not establish agreement across other platforms or BLAS implementations. Their displayed magnitudes are read from the current run. No tolerance was relaxed to accommodate them, and no final-time solution or speed is reported for a failed run.

## Report and repository

- [x] The three required Python excerpts exactly match the executable functions and their embedded `lstlisting` text. No external listing import is used.
- [x] LaTeX was compiled until references resolved. The final log contains no overfull boxes, underfull boxes or undefined references.
- [x] The fresh report checker passed against the final saved outputs and freshly compiled PDF.
- [x] All 10 final pages were rendered and visually inspected. All six figures were inspected at their rendered report size. The enlarged Figure 5 uses readable stacked surfaces with common scales and the correct orientation.
- [x] Figure placement statements were checked: Figures 1, 2, 3 and 6 are below their introductions; Figures 4 and 5 are on the following page, as stated.
- [x] Equation numbering and the three complete listings were inspected. Requested numerical answers are clearly labelled, with counts and wave-speed answers emphasised in the tables.
- [x] Standalone compilation using only `main.tex`, `sections/` and `figures/` passed. Its 10-page PDF has identical extracted page text to the submission.
- [x] The report has **10 pages**, including references and truthful AI disclosure, within the ten-page limit.
- [x] `.gitignore` covers builds and caches. Previously tracked temporary artifacts were non-destructively untracked; their local copies were retained. Original materials and the source archive remain untouched. No history was rewritten.
- [x] The README documents the actual command order, including validation before macro generation. The pipeline was exercised from an exported clean checkout using the installed primary Python environment.
- [x] The final Git diff was inspected for unintended changes; all new files and staged removals were reviewed.

No unresolved implementation or document defect remains. Portability of the unstable residual magnitudes is limited as described above. Nothing has been submitted to Turnitin or sent to another person.
