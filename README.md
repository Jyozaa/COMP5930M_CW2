# Scientific Computation Coursework 2

The submission document is **[answers/main.pdf](answers/main.pdf)**. The editable entry point is **[answers/main.tex](answers/main.tex)**. Upload the contents of `answers/` to Overleaf and choose `main.tex` as the main document. All figure paths and section inputs are relative. No Python execution is needed to compile the supplied report.

The original files are `gpt_copy_cw2.pdf`, `Scientific_Computation_CW2_Maths_Audited.md`, `Scientific_Computation_CW2_Maths_Audited.pdf` and `Archive.zip`. They are preserved. The archive was extracted into `materials/`, keeping its week directories and excluding Apple metadata. `materials/README.md` records the located teaching evidence.

## Reproduce the numerical work

From this project directory, with Python 3.11 or later:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python src/run_experiments.py
.venv/bin/python src/validate.py
.venv/bin/python src/sync_listings.py
.venv/bin/python src/sync_listings.py --check
```

`requirements-lock.txt` records the exact packages used here; the Python and numerical library versions are also saved in `results/summary.json`. Small floating-point variations across environments are possible. The failed downwind Newton trajectory is especially sensitive to roundoff after large updates. Its nonconvergence is reported without inventing a final-time result.

`run_experiments.py` regenerates the numerical output files and every final figure. It also regenerates `answers/sections/numbers.tex` directly from the computed values. `validate.py` performs focused independent numerical checks and saves `results/validation.json`. `sync_listings.py` extracts the required functions from the executable modules, saves the exact excerpts under `answers/code/` and embeds them in the section files inside `lstlisting`. The `--check` mode verifies exact agreement.

## Compile the report

With Tectonic installed:

```bash
mkdir -p build
tectonic --keep-logs --keep-intermediates --outdir build answers/main.tex
cp build/main.pdf answers/main.pdf
```

Tectonic automatically reruns LaTeX to resolve references. It may download TeX packages on its first execution. With a conventional TeX installation, compile from `answers/`:

```bash
cd answers
pdflatex -output-directory=../build main.tex
pdflatex -output-directory=../build main.tex
cp ../build/main.pdf main.pdf
```

The report uses ordinary LaTeX packages and embedded Python listings. It does not use shell escape or external listing imports.

For PDF rendering and automatic document checks, install the optional tooling:

```bash
.venv/bin/python -m pip install pymupdf
.venv/bin/python src/check_report.py
```

Page renders and exploratory material belong in `build/`. They are kept out of `answers/`.

## Files and numerical conventions

- `src/fun_burgers.py`: upwind and downwind residual functions; analytical Jacobians.
- `src/burgers.py`: explicit time-stepping loop for implicit Euler, with undamped Newton at each time level. The required nonlinear solve uses the Unit 14 forward-difference Jacobian.
- `src/diffusion.py`: sparse stencil assembly, source and boundary indexing; unpreconditioned CG on the interior matrix.
- `results/`: complete time histories (`.npz`), per-step CSV files, Newton residual histories and numerical summaries. Each failure is labelled.
- `answers/requirements.md`: every subquestion and the resolved interpretation of inconsistent instructions.
- `answers/verification.md`: final verification record.

Burgers uses endpoint-inclusive grids: 100 points imply h=1/99 in 1(c,e); the explicitly prescribed h=0.01 in 1(d) implies a separate 101-point run. The value at the initial jump is taken as one. Newton stops at the absolute Euclidean residual 1e-6, with at most ten updates per step. Counts exclude the initial point. Separate 11-update and 100-update diagnostics assess the failure without changing the required run.

Diffusion uses h=0.05 and 21 points per coordinate, with 361 interior unknowns. The source includes all edges of [0.1,0.3]^2. The Unit 20 notebook mapping is k=i*n+j, with i the x index. CG uses the absolute Euclidean residual <=1e-6 (`rtol=0, atol=1e-6`), a zero initial guess and no preconditioner. A callback counts updates; `info=0` is treated as convergence status, not an iteration count. The supplied Unit 18 contains quadrature; the report explicitly identifies this mismatch and uses the supplied Unit 20/27/29 material.

The report includes a truthful declaration of substantial Codex assistance. No information beneath intentional redactions was reconstructed. No submission or communication to others has been performed.
