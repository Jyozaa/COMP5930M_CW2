# Final verification record

Completed on 7 December 2026. Submission: `main.pdf`. Editable entry point: `main.tex`.

## Requirements

Every subquestion in `requirements.md` is answered. Both exercises are complete. The report has **9 pages**, including references and the AI declaration, within the 10-page limit. It includes three required source listings, six figures and two result tables. The original brief controls the interpretation; all known source mismatches are documented.

## Numerical reproduction

The final experiment script was executed in a fresh Python process with a newly created `results/` directory. Its complete numerical summary matched the preceding run exactly. Full precision is retained in the saved arrays and JSON files. Display rounding occurs only when generating report macros or presenting the diagnostic residuals.

- Upwind, nu=0.01, m=100: 100 accepted time steps, 301 Newton updates; c_num=0.4593330058182149.
- Separate h=0.01 upwind experiment, m=101: 301 updates; c_num=0.45967833167266126.
- Downwind, nu=0.01, m=100: 100 accepted time steps, 301 updates; c_num=0.5492130768181277.
- Downwind, nu=0.001: fails at time step 1 after ten updates. No final-time profile or speed is reported. Separate caps of 11 and 100 also fail there.
- Upwind, nu=0.001, m=100: 100 accepted time steps, 305 updates; c_num=0.3723179666876473.
- Unpreconditioned CG with absolute Euclidean tolerance 1e-6: 54, 77 and 84 updates for mux=1, 0.1 and 0.01 respectively, with muy=1 throughout. Each returns info=0. Each preceding residual is above the tolerance.

The saved diagnostics and iteration counts are in `../results/summary.json`. Every reported position and speed was compared with the rendered PDF. Scientific-notation residuals use the generated macros; the five diagnostic residual mantissas were also checked against their saved histories.

## Independent mathematical checks

`../src/validate.py` passed all checks and saved `../results/validation.json`.

- Analytical upwind and downwind Jacobians agree with independent central differences, with relative infinity-norm errors below 1.3e-10.
- The forward-difference Jacobian used in the reported Newton runs agrees with those analytical expressions.
- All saved Burgers time steps satisfy the prescribed residual tolerance. Boundary values are retained. Constant profiles give zero residual when their boundary data match.
- Rerunning the completed Burgers experiments using analytical Jacobians gives the same update counts and solution histories within 2.9e-10.
- The diffusion stencil is exact, up to roundoff below 2.0e-14, for x(1-x)y(1-y) and its analytical forcing.
- Every interior diffusion matrix is symmetric positive definite. Its condition number agrees with the sine-mode expression in the report.
- CG and sparse direct solutions differ by less than 4.2e-9 at every node. Direct solves are used only for this independent validation.
- All 25 source nodes are present, including the source-square edges. All 80 boundary values are zero.
- Moving the source-loop residual assignment outside the loop leaves the brief's final residual unchanged.

## Source excerpts

`../src/sync_listings.py --check` passes. All three `.py` excerpts in `code/` match the functions extracted from the final executable source. The embedded `lstlisting` text matches those same excerpts. Imports and the required matrix-indexing helper are included. No external listing import is used. All implementation and excerpt files parse as Python.

## Document checks

Tectonic compiled the final source with reference resolution. The final log contains no overfull boxes or undefined references. The final compile emits no TeX warnings.

`../src/check_report.py` passed; results are recorded in `../results/document_checks.json`. Every section input and figure path resolves within `answers/`. The PDF is typeset and has extractable text. No generated extraction markers appear in the visible listings.

All nine final report pages were rendered and visually inspected. All six final figures were inspected at report size. Equations and captions agree with the code. Surface axes use the documented x/y orientation and equal horizontal dimensions. Tick-label collisions were removed. The surfaces share the same vertical range and colour scale. Listings are complete and readable, with no clipped lines.

The location statements were checked after compilation: Figures 1, 2, 3 and 6 are below their introductions on the same page. Figures 4 and 5 are on the following page, as stated. The original brief's mathematical pages and both audited references were visually checked before implementation. Relevant lecture pages and actual notebook outputs were also inspected.

A standalone copy containing only `main.tex`, `sections/` and `figures/` was compiled successfully under `../build/standalone_source/`. Its nine-page PDF has identical extracted page text to the submission PDF. This confirms that no source file or teaching-material path is required to compile the report after moving it to Overleaf.

## Status

No unresolved implementation or document defects remain. The failed low-viscosity downwind calculation is a reported experiment outcome. The report does not treat Newton failure as proof that the nonlinear system has no root. The grid-spacing discrepancy and the CG tolerance interpretation are explicit. Intentional redactions were not reconstructed.

The report states the substantial Codex assistance truthfully. Nothing has been submitted to Turnitin or sent to another person.
