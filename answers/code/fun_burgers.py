import numpy as np

def fun_burgers(uk, ukp, dt, h, nu, ua, ub):
    m = ukp.size
    u = uk[:, 0]
    uOld = ukp[:, 0]
    f = np.zeros((m, 1), dtype=np.float64)
    f[0, 0] = u[0] - ua
    for i in range(1, m-1):
        f[i, 0] = ((u[i] - uOld[i]) / dt
                + u[i] * (u[i] - u[i-1]) / h
                - nu * (u[i+1] - 2*u[i] + u[i-1]) / h**2)
    f[m-1, 0] = u[m-1] - ub
    return f
