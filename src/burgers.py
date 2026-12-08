"""Implicit Euler and undamped Newton, adapted from the Unit 14 notebook."""
import numpy as np
from numpy.linalg import norm
from fun_burgers import fun_burgers, fun_burgers_downwind, jac_burgers


def initialData(m):
    x = np.linspace(0., 1., m).reshape((m, 1))
    return (x <= 0.1).astype(np.float64)


def fdJacobian(x, fnon, F0, *fnonargs):
    n = x.size
    J = np.zeros((n, n), dtype=np.float64)
    eps = 10e-8  # Unit 14's forward-difference increment
    for k in range(n):
        xb = x.copy()
        xb[k] = xb[k] + eps
        F = fnon(xb, *fnonargs)
        J[:, k] = ((F - F0) / eps).ravel()
    return J


def myNewtonSys(fnon, x0, tol, maxk, *fnonargs, analytical=False,
                downwind=False):
    k = 0
    x = x0.copy()
    F = fnon(x, *fnonargs)
    residuals = [float(norm(F, 2))]
    while norm(F, 2) > tol and k < maxk:
        if analytical:
            J = jac_burgers(x, *fnonargs, downwind=downwind)
        else:
            J = fdJacobian(x, fnon, F, *fnonargs)
        try:
            delta = np.linalg.solve(J, -F)
        except np.linalg.LinAlgError:
            return x, k, residuals, False
        x = x + delta
        k += 1
        F = fnon(x, *fnonargs)
        residuals.append(float(norm(F, 2)))
        if not np.isfinite(residuals[-1]):
            return x, k, residuals, False
    return x, k, residuals, bool(norm(F, 2) <= tol)


def burgersModel(dtIn, nTimeSteps, mIn, nu, downwind=False,
                 tol=1e-6, maxk=10, analytical=False):
    dt = dtIn
    m = mIn
    h = 1/(m-1)
    uOld = initialData(m)
    sols = [uOld.copy()]
    counts = []
    residuals = []
    fnon = fun_burgers_downwind if downwind else fun_burgers
    for k in range(nTimeSteps):
        u, iters, history, converged = myNewtonSys(
            fnon, uOld, tol, maxk, uOld, dt, h, nu, 1., 0.,
            analytical=analytical, downwind=downwind)
        counts.append(iters)
        residuals.append(history)
        if not converged:
            return dict(sols=np.array(sols), counts=counts,
                        residuals=residuals, converged=False,
                        failed_step=k+1, failed_iterate=u)
        uOld = u
        sols.append(uOld.copy())
    return dict(sols=np.array(sols), counts=counts,
                residuals=residuals, converged=True, failed_step=None)
