# Requirements and completion checklist

Authority: visible pages of `../gpt_copy_cw2.pdf`. The two audited references were read and their mathematical content compared with the original rendered pages. Original files and `Archive.zip` remain unchanged. Intentional redactions were not interpreted.

| Part | Required work and settings | Final location |
|---|---|---|
| 1(a), 6 marks | Implement full m-vector residual `fun_burgers(uk,ukp,dt,h,nu,ua,ub)`, implicit Euler, upwind convection, central diffusion, both Dirichlet rows; Unit 14 approach | Report 1(a), `code/fun_burgers.py`, `../src/fun_burgers.py` |
| 1(b), 4 marks | Derive all three interior Jacobian entries | Report 1(b), independent numerical check |
| 1(c), 2 marks | nu=0.01, dt=0.01, m=100, T=1; step at x=0.1; left=1, right=0; plot final profile; sum Newton updates | Report 1(c), `figures/burgers_upwind.pdf`, saved histories |
| 1(d), 1 mark | nu=0.01, dt=0.01, h=0.01; p(t)=sum(u)/m; speed=(p(1)-p(0))/1 | Report 1(d), separate 101-point experiment |
| 1(e), 7 marks | Forward/downwind convection; m=100, dt=0.01, nu=0.01, T=1; plot, total updates, speed. Repeat downwind nu=0.001 and assess convergence. Repeat original upwind nu=0.001, compare, give speed | Report 1(e), comparison and failure figures, saved failed iteration |
| 2(a), 6 marks | Derive second-order anisotropic negative-Laplacian stencil, directions explicit | Report 2(a) |
| 2(b), 5 marks | Modify Unit 20 `laplacianMatrix(mux,muy,n)`; include source | Report 2(b), exact embedded listing and `code/laplacianMatrix.py` |
| 2(c), 3 marks | `source_function(k,n)`, coordinates from long-vector index; inclusive [0.1,0.3]^2; include source | Report 2(c), exact embedded listing and `code/source_function.py` |
| 2(d), 2 marks | h=0.05, mux=muy=1, tol=1e-6; no preconditioner; CG count and surface | Report 2(d), `figures/diffusion_isotropic.pdf` |
| 2(e), 4 marks | mux=0.1 and 0.01; muy=1; repeat h/tol; no preconditioner; both surfaces and counts | Report 2(e), `figures/diffusion_anisotropic.pdf` |
| Submission | One typeset PDF, <=10 pages, legible equations/listings, sources used cited; individual work; submission via Turnitin | `main.pdf`; truthful AI statement included |

## Resolved interpretations

- Unit 14 notebook cells 5 and 11 include endpoints: h=1/(m-1). Parts 1(c,e) therefore use 100 points and h=1/99. Part 1(d) independently prescribes h=0.01 and uses 101 points. Its result and the 100-point speed are both labelled.
- The initial value at the jump is chosen as u(0.1,0)=1 (inclusive left plateau). This matters on the 101-point grid, where the node lies exactly at the jump. The original figure does not specify the value at that single discontinuity.
- Newton settings come from Unit 14: Euclidean residual <=1e-6; forward-difference increment 10e-8; previous solution as initial guess. The implementation uses at most 10 updates, correcting the notebook's `k <= maxk` off-by-one and returning an explicit failure. Successful runs require fewer than 10 updates per step. The low-viscosity downwind case is also checked with 11 and 100 updates separately.
- Unit 14 slides mention a line-search solver, but its notebook actually calls undamped `myNewtonSys`. Follow the notebook, as requested by the user. No line search, damping or change to the convection update is introduced.
- Unit 20 notebook cell 6 uses zero-based k=i*n+j. This differs from the slide's one-based k=i+n*(j-1). The implementation consistently follows the notebook, taking i as the x index. Plot meshes use `indexing='ij'` to avoid transposing anisotropy.
- The provided Unit 18 is numerical integration; it contains no diffusion/CG solver. Use the specified Unit 20 assembly and Unit 27 CG theory; the Unit 29 notebook supplies SciPy CG and the iteration callback.
- Part 2(e)'s self-reference is interpreted as repeating 2(d) with new coefficients.
- CG tolerance is the absolute Euclidean residual <=1e-6, following the explicit residual test in Unit 26. SciPy is called with rtol=0 and atol=1e-6. This choice is stated in the report. Counts exclude the initial point.
- Unit 20 assembles zero boundary rows; the zero Dirichlet values are eliminated for an SPD CG matrix. This is algebraic elimination, not preconditioning.
- The repeated residual assignment inside the brief's `laplaceF` source loop is moved outside, as in Unit 20 cell 14. Both produce the same final residual; this equivalence is validated.
- The audit claims a cover title of "Coursework 1", but the title area of the supplied original is obscured. No hidden title is recovered. The requested deliverable is labelled Coursework 2.
- No external numerical method is needed. NumPy, SciPy and Matplotlib are all demonstrated in the supplied notebooks.

## Refinement review, 8 December 2026

All ten subquestions were compared again with rendered original pages 2-7, including the printed mark allocation. Units 14 and 20 were rechecked against their actual code cells and slides. Unit 18's title and contents confirm the documented quadrature mismatch. Unit 26's absolute residual convention and Unit 29's CG callback are retained. Unit 27, pages 19-21, supports the spectral explanation.

- The numerical solver modules are preserved. The experiment runner's numerical calls and parameters are unchanged.
- Every experimental value in the written answers is a macro generated by `../src/report_numbers.py` from saved outputs. Redundant per-step update distributions were removed. Failure residuals and validation measurements are generated too.
- The document checker compares those macros with current saved values, instead of fixed diagnostic mantissas from another environment. Figure hashes are checked against the saved experiment manifest.
- The explanation of 2(e) now uses a common discrete sine basis. The source projections remain fixed while the eigenvalues change. The condition number is retained. No universal monotonic claim is made.
- Figure 5 uses enlarged vertically stacked surfaces with a shared colour scale. Its top/bottom caption and following-page reference agree with the layout.
- Supplementary derivations in 1(e) were shortened. The requested results remain clearly labelled in the tables.
- All original mathematical validation thresholds are retained. A common-basis check was added without replacing existing tests.
- Cache and duplicate build artifacts are ignored and non-destructively untracked. Original materials remain in place.

## Final checks

See `verification.md`, `../results/validation.json` and `../results/document_checks.json` for the completed numerical and document checks. Environment comparisons are recorded in `../results/reproducibility_checks.json`.
