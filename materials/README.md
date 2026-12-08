# Supplied materials and evidence used

Extracted from `../Archive.zip`, preserving the archive's original week directories. Apple metadata files were excluded. The archive contains no Week 5 directory; no missing teaching material was invented. The nested Week 9 example-matrix ZIP is retained as supplied; it is not needed for these experiments.

The original assignment is `../gpt_copy_cw2.pdf` (9 pages). Both `../Scientific_Computation_CW2_Maths_Audited.md` and its 5-page PDF were read. Equations and settings were checked against rendered original pages 2-7. The visible submission requirements on pages 1, 8 and 9 were inspected. Text under black rectangles was not used.

## Located teaching evidence

- `WEEK6/COMP5930M_Unit14.ipynb`: cells 3,5,7,9,11 define undamped Newton, column-vector initial data, endpoint residuals, forward FD Jacobian and implicit time stepping. Output of cell 12 shows residual norms per update. Cell 14's output uses plain Matplotlib line plots with axes x and u(x,t).
- `WEEK6/Unit14.pdf`: page 6 defines endpoint-inclusive grid, page 10 analytical Jacobian structure, pages 12-14 time stepping and nonlinear residual. Its line-search call differs from the notebook; the actual notebook is followed.
- `WEEK 7/COMP5930M_Worksheet5_Solutions.ipynb`: code and outputs in cells 16-25 repeat the implicit scheme; cell 21 uses sum(u)/m for a final mean. Cells 9-15 distinguish time-stepping stability from nonlinear convergence.
- `WEEK6/COMP5930M_Worksheet4_Solutions.ipynb`: cells 1-7 implement Newton with a residual-decreasing line search. Inspected to establish that it is a separate method, not used in the fixed Newton experiment.
- `WEEK 8/COMP5930M_Worksheet6_Solutions.ipynb`: cells 4,6,8 supply FD Jacobian and implicit time stepping. Its code and printed convergence outputs were inspected.
- `WEEK 8/COMP5930M_Unit20.ipynb`: cells 4,6,8,14,16 assemble LIL then CSC, define indexFD=i*n+j, classify boundary nodes and build residual. Cells 18 and 20 include actual sparse assembly and coolwarm solution-surface outputs. The isotropic example is symmetric so a transpose in its default meshgrid is visually hidden. Here an ij mesh preserves the stated x/y mapping for anisotropy.
- `WEEK 8/Unit20.pdf`: pages 7-10 give central differences, stencil assembly and Dirichlet constraints. Page 9 uses a different flattening convention from the notebook; notebook indexing is used consistently.
- `WEEK 7/Unit18.pdf`: checked in full; numerical integration, not a PDE/CG solver. This establishes a source mismatch in the brief's part 2(d).
- `WEEK 10/COMP5930M_Unit26.ipynb`: cells 5-10 use an absolute Euclidean residual and show iteration counts excluding x0.
- `WEEK 10/Unit27.pdf`: page 5 assumes SPD, page 19 gives unpreconditioned CG recurrence; page 21 discusses eigenvalue-dependent convergence.
- `WEEK 11/COMP5930M_Unit29.ipynb`: cells 8-9 use unpreconditioned scipy CG and inspect info; cell 12 counts iterations with a callback. The preconditioner in the later examples is deliberately omitted, as required by this brief.
- `JHK_CW1.pdf`: 13 pages, read for presentation continuity: compact title, numbered equations, labelled subparts, booktabs-style tables and embedded code listings. The report's page limit takes priority over CW1's length. Its AI declaration does not describe this work; a new truthful declaration is provided.

All notebook code cells and text outputs were extracted for inspection under `../build/inspection/`. Relevant PNG outputs and lecture pages were rendered and inspected there. This build directory is not part of the submission.
