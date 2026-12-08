---
title: "Scientific Computation — Audited Mathematical Reference"
subtitle: "For gpt_copy_cw2.pdf | faithful notation separated from implementation notes"
author: "Reference prepared from the visible, rendered assessment brief"
date: "7 December 2026"
geometry:
  - margin=23mm
fontsize: 10pt
colorlinks: true
---

> **Source and scope.** The authority for this reference is the *visible rendered content* of `gpt_copy_cw2.pdf` (9 pages). The intentional black redactions are not interpreted. **Part A** transcribes the mathematical notation as printed (with typographic cleanup only) and records the requested numerical settings. **Part B** contains *our own* implementation clarifications and flags possible brief errors. It must not be mistaken for additional assignment instructions. This is a companion reference, **not** a replacement for the original brief or Unit 14/18/20 templates.

# Part A — As printed in the original brief

## Exercise 1 — One-dimensional Burgers' equation (pages 2–4)

### Governing PDE, equation (1) — page 2

$$
\frac{\partial u}{\partial t}
+u\frac{\partial u}{\partial x}
=\nu\frac{\partial^2u}{\partial x^2}. \tag{1}
$$

The brief specifies boundary conditions $u(a,t)=u_a$, $u(b,t)=u_b$ for all $t$, and an initial condition $u(x,0)=u_0(x)$. The printed symbol for kinematic viscosity is **$\nu$ (Greek nu)**; it specifies $\nu=0$ for inviscid and $\nu>0$ for viscous Burgers' equation.

### Upwind spatial convection term — page 2

$$
U_i^k\left(\frac{U_i^k-U_{i-1}^k}{h}\right).
$$

### Implicit-Euler discrete residual, equation (2) — page 2

$$
F_i(\mathbf U)
=\frac{U_i^k-U_i^{k-1}}{\Delta t}
+U_i^k\left(\frac{U_i^k-U_{i-1}^k}{h}\right)
-\nu\left(\frac{U_{i+1}^k-2U_i^k+U_{i-1}^k}{h^2}\right)
=0. \tag{2}
$$

The printed interior-node range is $i=2,3,\ldots,m-1$, with $m$ uniformly distributed nodes and spatial grid size $h$.

### 1(a) — page 2–3 [6 marks]

Implement the residual function using the *printed* function signature (shown here without adding the absent colon):

```python
def fun_burgers( uk, ukp, dt, h, nu, ua, ub )
```

As defined in the brief: `uk` is $\mathbf U^k$ (size $m$), `ukp` is $\mathbf U^{k-1}$, `dt` is $\Delta t$, `h` is spatial grid size, and `nu` is $\nu$. Enforce $u(0,t)=u_a$ and $u(1,t)=u_b$. Follow Unit 14.

### 1(b) — page 3 [4 marks]

Derive the three nonzero elements of Jacobian row $i$ for equation (2):

$$
\frac{\partial F_i}{\partial U_{i-1}},\qquad
\frac{\partial F_i}{\partial U_i},\qquad
\frac{\partial F_i}{\partial U_{i+1}}.
$$

*These expressions are questions to be derived, not given formulas.*

### 1(c) — page 3 [2 marks]

Solve equation (2) using `fun_burgers.py` and the PDE solver template from Unit 14, with **$\nu=0.01$, $\Delta t=0.01$, $m=100$, $T=1$**. The initial condition is a unit step at **$x=0.1$** (Figure 1, page 4), with **$u(0,t)=1$, $u(1,t)=0$**. Plot $u(x,T)$ at $T=1$ and report the **sum of Newton iterations over all time steps**.

### 1(d) — page 3 [1 mark]

Find average numerical wave speed $c_{\mathrm{num}}$ for **$\nu=0.01$, $\Delta t=0.01$, $h=0.01$**. The printed hint estimates the wavefront position as

$$
p(t)=\frac{1}{m}\sum_{i=1}^{m}u_i(t).
$$

Use $p(0)$ and $p(1)$ to estimate the average wave speed. **The factor printed is $1/m$**, not $h$; this section does not replace it with a different formula.

### 1(e) — pages 3–4 [7 marks]

Replace the convection discretisation by the *downwind* formula, equation (3):

$$
U_i^k\left(\frac{U_{i+1}^k-U_i^k}{h}\right). \tag{3}
$$

With **$m=100$, $\Delta t=0.01$, $\nu=0.01$**, plot the solution at $T=1$, report total Newton iterations and average $c_{\mathrm{num}}$. Then repeat the **downwind** experiment with **$\nu=0.001$**, address numerical convergence, repeat with the **original upwind** formula for **$\nu=0.001$**, compare, and report the requested wave speed.

## Exercise 2 — Anisotropic diffusion and conjugate gradient (pages 5–7)

### PDE, equation (4) — page 5

$$
-\left(\mu_x\frac{\partial^2u}{\partial x^2}
+\mu_y\frac{\partial^2u}{\partial y^2}\right)
=f(x,y),\qquad (x,y)\in(0,1)\times(0,1). \tag{4}
$$

The printed boundary condition is $u=0$ on $\Gamma$ (boundary of the unit square). The conductivity coefficients are **$\mu_x>0$** and **$\mu_y>0$**.

### 2(a) — page 5 [6 marks]

The two printed second-order finite differences are

$$
\frac{\partial^2u}{\partial x^2}\approx
\frac{u_{i-1,j}-2u_{i,j}+u_{i+1,j}}{h^2},
\qquad
\frac{\partial^2u}{\partial y^2}\approx
\frac{u_{i,j-1}-2u_{i,j}+u_{i,j+1}}{h^2}.
$$

The resulting printed discrete equation is

$$
-\mu_x\left(\frac{u_{i-1,j}-2u_{i,j}+u_{i+1,j}}{h^2}\right)
-\mu_y\left(\frac{u_{i,j-1}-2u_{i,j}+u_{i,j+1}}{h^2}\right)
=f_{i,j}.
$$

The **question asks you to find** the following stencil (its entries are not supplied by the brief):

$$
S=\begin{bmatrix}
s_{11}&s_{12}&s_{13}\\
s_{21}&s_{22}&s_{23}\\
s_{31}&s_{32}&s_{33}
\end{bmatrix}.
$$

### 2(b) — page 5 [5 marks]

Modify the `laplacianMatrix` function from Unit 20 using the anisotropic coefficients $\mu_x,\mu_y$ and the stencil from 2(a). Include source code for **`laplacianMatrix( mux, muy, n )`**.

### 2(c) — page 6 [3 marks]

The brief prints a `laplaceF(u,A,n)` example. The core *as-printed* Python listing is reproduced below, **without repairing its loop placement or making other changes**:

```python
def laplaceF( u, A, n ):
    N = n**2
    f = sp.sparse.lil_array((N, 1), dtype=np.float64)

    # Find the internal nodes and the boundary nodes
    intNodes, extNodes = boundaryConditions(n)

    # Evaluate the nonlinear Laplacian equation
    Au = A[intNodes,:] @ u
    Fu = sp.sparse.lil_array((N, 1), dtype=np.float64)

    # Evaluate the nonlinear function F(x,y)
    for k in intNodes:
        Fu[k,0] = source_function(k,n)
        f[intNodes] = Au - Fu[intNodes]

    # Set value of U at boundary nodes
    f[extNodes] = u[extNodes]

    return f.tocsc()
```

Implement **`source_function(k,n)`**, returning the indicator function from equation (5):

$$
f(x,y):=\begin{cases}
1,&\text{if }x\geq0.1\text{ and }x\leq0.3\text{ and }y\geq0.1\text{ and }y\leq0.3,\\
0,&\text{otherwise}.
\end{cases} \tag{5}
$$

The inequalities in the printed brief are **inclusive** ($\geq$ and $\leq$). Figure 2 (page 7) shows the heat-source square in red. The printed hint says to recover the coordinates $(x,y)$ from the long-vector index $k$ and the number of grid points $n$ in one direction. Include the function source code.

### 2(d) — page 7 [2 marks]

Use the Unit 18 solver with unpreconditioned conjugate gradient (CG), with `scipy.sparse.linalg.cg` permitted. The printed parameters are **$h=0.05$, $\mu_x=1$, $\mu_y=1$, $\mathrm{tol}=10^{-6}$**. Plot the solution surface and report the CG iteration count.

### 2(e) — page 7 [4 marks]

The brief **literally says**: “Repeat the experiment from (e)”. It then specifies **$\mu_x=0.1$** and **$\mu_x=0.01$** in two experiments, each with **$\mu_y=1$**, conjugate gradient **without a preconditioner** and **$\mathrm{tol}=10^{-6}$**. Plot both solution surfaces and report each CG iteration count.

> **As-printed inconsistency:** Part 2(e) refers to itself. The likely intended reference is 2(d), but this is an inference, **not** a corrected quotation.

## Report requirements visible in the brief (pages 1, 8–9)

The uploaded PDF's cover **prints “Coursework 1”**, although the filename is `gpt_copy_cw2.pdf`. It specifies **one PDF, no more than 10 pages**, and 40 marks total (20 marks per exercise). Page 9 says to submit via Turnitin, prepared in Word or LaTeX; handwritten mathematical formulas are permitted if legible but the document must include some typeset text. The black redaction boxes are intentional and are not analysed here.

# Part B — Implementation notes and ambiguity log (NOT printed instructions)

1. **Greek letter and operator corruption.** Extractors may turn $\partial$ into `ω`, $\nu$ into `ε`, $\mu$ into a different glyph and minus signs into arrows. Equations (1)–(5) above were checked visually from the rendered PDF.
2. **Superscripts mean different things.** In $U_i^k$, $k$ is a time-step index; in $h^2$, the 2 is an exponent. In $U_i^{k-1}$ the entire $k-1$ belongs to the superscript, not the subscript.
3. **1(a) code header.** The printed `def fun_burgers(...)` line has no trailing colon. Actual Python needs `:`. The missing colon is a feature of the *printed example*, not a mathematical requirement.
4. **1(c) versus 1(d) grid spacing.** If $m=100$ *includes both endpoints* on $[0,1]$, then $h=1/(m-1)=1/99$, not exactly $0.01$. The brief also explicitly sets $h=0.01$ in 1(d). **Check the Unit 14 template's node convention** rather than silently choosing a different grid.
5. **1(d) wavefront estimate.** The printed $p(t)=m^{-1}\sum_i u_i(t)$ is not silently replaced with $h\sum_i u_i(t)$. Use the given hint as the starting point; identify any alternative interpretation explicitly.
6. **1(e) convection sign and direction.** The upwind numerator is $U_i^k-U_{i-1}^k$; the downwind numerator is $U_{i+1}^k-U_i^k$. These must not be swapped.
7. **2(a) sign and coordinates.** The diffusion PDE has a **leading minus** before both terms. The $x$-difference changes the $i$ index, and the $y$-difference changes the $j$ index. The stencil requested in 2(a) should be derived from this exact convention, not imported without checking.
8. **2(c) code formatting.** The example places `f[intNodes] = Au - Fu[intNodes]` *inside* the source-function loop. That is faithfully reproduced in Part A. Whether to refactor it is an implementation decision to validate separately; the brief does not instruct you to change it. `source_function` is required to return the value of the indicator function with *inclusive* boundaries.
9. **2(c) flattened indexing.** How $k$ maps to $(x,y)$ depends on the ordering in Unit 20 / `boundaryConditions(n)`; the assignment itself does not specify row-major versus column-major ordering. Do not assume without checking the supplied code.
10. **2(d–e) tolerance and CG iteration count.** Preserve the printed tolerance $10^{-6}$ and the instruction to use **no preconditioner**. Check the installed SciPy function signature and define the iteration-counting convention consistently; do not invent results.
11. **2(e) self-reference.** Treat “Repeat the experiment from (e)” as an *apparent typo* and explain that reading it as a reference to 2(d) is an interpretation.
12. **Numbering and title.** The file name implies CW2, but its printed title is “Coursework 1”. This reference does not silently change the cover text.

## Final visual-check checklist

- [ ] Compare each sign, Greek symbol, exponent, subscript, inequality and equation number against the original rendered PDF.
- [ ] Compare the full 1(a) and 2(c) function names and arguments against the printed listings.
- [ ] Check all case-specific $\nu$, $\Delta t$, $h$, $m$, $T$, $\mu_x$, $\mu_y$ and $\mathrm{tol}$ values.
- [ ] Cross-check the mesh and flattened-vector conventions using the **actual** Unit 14, 18 and 20 templates.
- [ ] For ambiguous statements, preserve the original wording and clearly label any assumption used in code or report.
- [ ] Use the source PDF as final authority; this reference is a readable aid, not a substitute for it.

## Suggested instruction when attaching both files to another chat

> Read the original rendered `gpt_copy_cw2.pdf` as the source of truth. Use `Scientific_Computation_CW2_Maths_Audited.md` or its companion PDF only as a mathematically readable aid. Part A is a careful transcription of visible equations and settings, while Part B contains clarifications and flagged ambiguities **not present as instructions in the brief**. If there is any discrepancy, check the rendered original and report it before implementing. Ignore the intentional black redaction boxes. Do not silently change signs, indices, tolerances or numerical parameters; use the provided lecture templates to resolve grid and indexing conventions.
