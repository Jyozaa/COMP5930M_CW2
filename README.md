# Scientific Computation Coursework 2

Submit **[answers/main.pdf](answers/main.pdf)**. The editable entry point is **[answers/main.tex](answers/main.tex)**. Upload the contents of `answers/` to Overleaf and choose `main.tex`. All section and figure paths are relative. The supplied PDF includes a truthful declaration of substantial Codex assistance.

## Reproduce from a clean checkout

Use Python 3.11 or later. Install Tectonic separately to compile the report. From the repository root, run these commands in order and stop if any command fails:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt -r requirements-report.txt
mkdir -p build
.venv/bin/python src/run_experiments.py
.venv/bin/python src/validate.py
.venv/bin/python src/report_numbers.py
.venv/bin/python src/sync_listings.py
.venv/bin/python src/sync_listings.py --check
tectonic --keep-logs --keep-intermediates --outdir build answers/main.tex
cp build/main.pdf answers/main.pdf
.venv/bin/python src/check_report.py
```

`run_experiments.py` regenerates the saved experiments and all six figures. Its artifact manifest associates those figures with the saved numerical files. `validate.py` performs the independent mathematical checks and records their measured errors. Run it before `report_numbers.py`, which generates `numbers.tex` and `results/report_values.json` from the saved outputs. The report checker recomputes these values and checks every experimental macro against the freshly compiled PDF. It also detects stale figure files.

`sync_listings.py` extracts the three required excerpts from the executable source. It saves them in `answers/code/` and embeds the same Python text inside the relevant `lstlisting` environments. `--check` verifies exact agreement.

`requirements-lock.txt` records the exact package versions used in the initial implementation. Installing that lock file is an option on compatible Python versions. The versions used for each regenerated experiment are recorded in `results/summary.json`. `requirements.txt` permits compatible numerical packages; `requirements-report.txt` adds PDF inspection tools.

## Floating-point sensitivity

The completed Burgers and CG solutions are expected to agree within numerical tolerances across environments. The low-viscosity downwind Newton trajectory is unstable: roundoff can change the residual magnitudes after large updates, especially in the separate 100-update diagnostic. The report therefore reads those values from the current run and does not compare them with fixed diagnostic mantissas from another computer.

This permits variation in a failed trajectory without relaxing the mathematical checks. Analytical Jacobians are still checked independently, and every accepted time-step residual is re-evaluated. Diffusion checks retain the SPD test and comparison with a direct solve. The common sine basis is checked against each matrix, with fixed source projections. A failed run has no reported final-time profile or speed.

## Compile without rerunning Python

The tracked `answers/` folder contains all required report inputs. With Tectonic:

```bash
mkdir -p build
tectonic --keep-logs --keep-intermediates --outdir build answers/main.tex
cp build/main.pdf answers/main.pdf
```

Tectonic resolves references automatically and may download TeX packages on its first use. With a conventional TeX installation:

```bash
mkdir -p build
cd answers
pdflatex -output-directory=../build main.tex
pdflatex -output-directory=../build main.tex
cp ../build/main.pdf main.pdf
cd ..
```

No shell escape or external listing import is required. Rendering and temporary compilation files belong in ignored `build/`. The final PDF remains in `answers/`.

## Files and conventions

The four original files are `gpt_copy_cw2.pdf`, `Scientific_Computation_CW2_Maths_Audited.md`, `Scientific_Computation_CW2_Maths_Audited.pdf` and `Archive.zip`. Their hashes are recorded in `materials/source_manifest.json`. They are unchanged. The extracted teaching references are retained in `materials/`; `materials/README.md` locates the examples used. Original redactions are not reconstructed.

- `src/fun_burgers.py`, `src/burgers.py` and `src/diffusion.py` contain the unchanged numerical solvers.
- `src/run_experiments.py` contains experiment orchestration and plotting. The refinement preserves its numerical calls and adds output metadata.
- `results/` contains the final reproducible outputs. Obsolete runs and duplicate report builds are kept outside the tracked deliverables.
- `answers/requirements.md` maps all ten subquestions to their answers. `answers/verification.md` records the checks actually performed.

Unit 14's endpoint-inclusive grids are retained: m=100 gives h=1/99 in 1(c,e); the prescribed h=0.01 in 1(d) requires the separate 101-node run. Initial data include the left value at the jump. Newton uses column vectors, undamped steps and the forward-difference Jacobian. It starts each time step at the previous solution and stops at absolute residual norm 1e-6, with at most ten updates. Separate diagnostics use caps of eleven and 100.

Unit 20's k=i*n+j indexing and sparse assembly are retained. Diffusion uses h=0.05 with zero boundary values eliminated before CG. CG starts at zero and uses no preconditioner, with `rtol=0, atol=1e-6`. Callback counts exclude the initial guess. The supplied Unit 18 covers quadrature; the report explains the justified use of Units 20, 26, 27 and 29 instead.

`.gitignore` excludes local environments and temporary outputs. Previously tracked cache and build files were untracked without deleting local copies. The final report and necessary figure files remain tracked. No Git history was rewritten, and nothing has been submitted externally.
