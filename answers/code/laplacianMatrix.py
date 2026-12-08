import numpy as np

import scipy as sp

def indexFD(i, j, n):
    return i*n + j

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
