"""Unit 20 stencil assembly and Unit 29's CG callback convention."""
import numpy as np
import scipy as sp


def indexFD(i, j, n):
    return i*n + j


def boundaryConditions(n):
    extNodes = []
    for j in range(n):
        extNodes.append(indexFD(j, 0, n))
        extNodes.append(indexFD(j, n-1, n))
        extNodes.append(indexFD(0, j, n))
        extNodes.append(indexFD(n-1, j, n))
    extNodes = np.unique(extNodes)
    intNodes = np.setdiff1d(np.arange(n**2), extNodes)
    return intNodes, extNodes


def laplacianMatrix(mux, muy, n):
    N = n**2
    A = sp.sparse.lil_array((N, N), dtype=np.float64)
    h = 1. / (n-1)
    # Centre, x+, x-, y+, y-, as in Unit 20.
    stencil = np.array([2*(mux+muy), -mux, -mux,
                        -muy, -muy]) / h**2
    for i in range(1, n-1):
        for j in range(1, n-1):
            localStencilIndices = [indexFD(i, j, n),
                                   indexFD(i+1, j, n),
                                   indexFD(i-1, j, n),
                                   indexFD(i, j+1, n),
                                   indexFD(i, j-1, n)]
            currentRow = indexFD(i, j, n)
            for m in range(5):
                A[currentRow, localStencilIndices[m]] += stencil[m]
    return A.tocsc()


def source_function(k, n):
    i = k // n
    j = k % n
    x = i / (n-1)
    y = j / (n-1)
    if 0.1 <= x <= 0.3 and 0.1 <= y <= 0.3:
        return 1.
    return 0.


def laplaceF(u, A, n):
    N = n**2
    f = sp.sparse.lil_array((N, 1), dtype=np.float64)
    intNodes, extNodes = boundaryConditions(n)
    Au = A[intNodes, :] @ u
    Fu = sp.sparse.lil_array((N, 1), dtype=np.float64)
    for k in intNodes:
        Fu[k, 0] = source_function(k, n)
    f[intNodes] = Au - Fu[intNodes]
    f[extNodes] = u[extNodes]
    return f.tocsc()


def diffusionSolver(mux, muy, h=0.05, tol=1e-6):
    n = int(round(1./h)) + 1
    A = laplacianMatrix(mux, muy, n)
    intNodes, extNodes = boundaryConditions(n)
    # Eliminate the prescribed zero boundary values before calling CG.
    Aint = A[intNodes, :][:, intNodes].tocsc()
    b = np.array([source_function(k, n) for k in intNodes])
    residuals = [float(np.linalg.norm(b))]

    def iteration_count(u):
        residuals.append(float(np.linalg.norm(b - Aint @ u)))

    uint, info = sp.sparse.linalg.cg(
        Aint, b, x0=np.zeros(b.size), rtol=0., atol=tol,
        maxiter=10*b.size, callback=iteration_count)
    u = np.zeros(n**2)
    u[intNodes] = uint
    return dict(u=u, Aint=Aint, b=b, n=n, info=info,
                iterations=len(residuals)-1, residuals=residuals)
