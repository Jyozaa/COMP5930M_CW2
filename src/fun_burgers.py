"""Burgers residuals, following Unit 14's full column-vector convention."""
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


def fun_burgers_downwind(uk, ukp, dt, h, nu, ua, ub):
    m = ukp.size
    u = uk[:, 0]
    uOld = ukp[:, 0]
    f = np.zeros((m, 1), dtype=np.float64)
    f[0, 0] = u[0] - ua
    for i in range(1, m-1):
        f[i, 0] = ((u[i] - uOld[i]) / dt
                + u[i] * (u[i+1] - u[i]) / h
                - nu * (u[i+1] - 2*u[i] + u[i-1]) / h**2)
    f[m-1, 0] = u[m-1] - ub
    return f


def jac_burgers(uk, ukp, dt, h, nu, ua, ub, downwind=False):
    """Analytical Jacobian, also used to check the template FD Jacobian."""
    m = uk.size
    J = np.zeros((m, m), dtype=np.float64)
    J[0, 0] = J[m-1, m-1] = 1.
    u = uk[:, 0]
    for i in range(1, m-1):
        if downwind:
            J[i, i-1] = -nu / h**2
            J[i, i] = 1/dt + (u[i+1]-2*u[i])/h + 2*nu/h**2
            J[i, i+1] = u[i]/h - nu/h**2
        else:
            J[i, i-1] = -u[i]/h - nu/h**2
            J[i, i] = 1/dt + (2*u[i]-u[i-1])/h + 2*nu/h**2
            J[i, i+1] = -nu/h**2
    return J
