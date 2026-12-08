"""Focused independent checks for the final numerical implementation."""
from pathlib import Path
import json
import numpy as np
import scipy as sp
from burgers import burgersModel, fdJacobian
from fun_burgers import fun_burgers, fun_burgers_downwind, jac_burgers
from diffusion import (indexFD, boundaryConditions, laplacianMatrix,
                       source_function, laplaceF)

ROOT = Path(__file__).resolve().parents[1]


def validate():
    summary = json.loads((ROOT/'results'/'summary.json').read_text())
    checks = {}
    rng = np.random.default_rng(5930)
    # Central differences are independent of the forward-FD solver Jacobian.
    m = 9
    uk = rng.uniform(-.2, 1.2, (m, 1))
    ukp = rng.uniform(0., 1., (m, 1))
    args = (ukp, .01, 1/(m-1), .01, 1., 0.)
    for down, fun in [(False, fun_burgers), (True, fun_burgers_downwind)]:
        J = jac_burgers(uk, *args, downwind=down)
        Jcentral = np.zeros_like(J)
        eps = 1e-6
        for k in range(m):
            xp, xm = uk.copy(), uk.copy()
            xp[k] += eps
            xm[k] -= eps
            Jcentral[:, k] = ((fun(xp, *args)-fun(xm, *args))/(2*eps)).ravel()
        error = np.linalg.norm(J-Jcentral, np.inf)/np.linalg.norm(J, np.inf)
        assert error < 1e-8
        f = fun(uk, *args)
        assert f[0, 0] == uk[0, 0]-1 and f[-1, 0] == uk[-1, 0]
        key = 'downwind' if down else 'upwind'
        checks[key+'_jacobian_relative_error'] = float(error)
        Jfd = fdJacobian(uk, fun, f, *args)
        assert np.linalg.norm(J-Jfd, np.inf)/np.linalg.norm(J, np.inf) < 1e-6
    # A constant profile is a discrete equilibrium with matching boundaries.
    u = np.full((9, 1), .7)
    for fun in [fun_burgers, fun_burgers_downwind]:
        assert np.max(np.abs(fun(u, u, .01, .125, .001, .7, .7))) == 0
    checks['constant_burgers_equilibrium'] = True

    for name in ['up100', 'up101', 'down100', 'up_low']:
        data = np.load(ROOT/'results'/(name+'.npz'))
        sols = data['sols']
        record = summary['newton'][name]
        histories = json.loads((ROOT/'results'/(name+'_newton_history.json')).read_text())
        assert sols.shape == (101, record['m'], 1)
        assert np.allclose(sols[:, 0, 0], 1., atol=1e-12, rtol=0)
        assert np.allclose(sols[:, -1, 0], 0., atol=1e-12, rtol=0)
        assert all(h[-1] <= 1e-6 for h in histories)
        assert sum(len(h)-1 for h in histories) == record['total_updates']
        assert sum(data['counts']) == record['total_updates']
        assert abs(sols[-1].mean()-sols[0].mean()-record['speed']) < 1e-14
        # Re-evaluate every implicit-Euler residual from the stored solutions.
        fnon = fun_burgers_downwind if record['convection']=='downwind' else fun_burgers
        residuals = [np.linalg.norm(fnon(sols[k], sols[k-1], .01,
                     record['h'], record['nu'], 1., 0.)) for k in range(1, 101)]
        assert max(residuals) <= 1e-6
        checks[name+'_max_recomputed_residual'] = float(max(residuals))
        # Independently run the analytical Jacobian at the same settings.
        r = burgersModel(.01, 100, record['m'], record['nu'],
                         downwind=record['convection']=='downwind', analytical=True)
        error = float(np.max(np.abs(sols-r['sols'])))
        assert r['converged'] and error < 1e-8
        assert sum(r['counts']) == record['total_updates']
        checks[name+'_analytical_history_max_difference'] = error
    failed = summary['newton']['down_low']
    assert not failed['converged'] and failed['failed_step']==1
    assert failed['p1'] is None and failed['speed'] is None
    checks['failed_downwind_not_reported_as_final_solution'] = True

    n = 21
    intNodes, extNodes = boundaryConditions(n)
    active = [k for k in range(n*n) if source_function(k, n)]
    expected = [indexFD(i, j, n) for i in range(2, 7) for j in range(2, 7)]
    assert active == expected
    assert len(intNodes)==361 and len(extNodes)==80
    checks['inclusive_source_nodes'] = len(active)
    mode = np.arange(1, n-1)
    sine = np.sqrt(2/(n-1))*np.sin(np.pi*np.outer(mode, mode)/(n-1))
    Q = np.kron(sine, sine)
    assert np.max(np.abs(Q.T@Q-np.eye(len(intNodes)))) < 1e-13
    b_reference = np.array([source_function(k, n) for k in intNodes])
    projections = Q.T@b_reference
    for name, mux in [('iso', 1.), ('aniso01', .1), ('aniso001', .01)]:
        A = laplacianMatrix(mux, 1., n)
        B = A[intNodes, :][:, intNodes].tocsc()
        assert (B-B.T).nnz==0
        eigs = np.linalg.eigvalsh(B.toarray())
        assert eigs[0] > 0
        eigenvalues = (4/.05**2 * (mux*np.sin(mode[:, None]*np.pi/(2*(n-1)))**2
                       + np.sin(mode[None, :]*np.pi/(2*(n-1)))**2)).ravel()
        mode_error = np.linalg.norm(B@Q-Q*eigenvalues, np.inf)/np.linalg.norm(B.toarray(), np.inf)
        assert mode_error < 1e-12
        assert np.allclose(np.sort(eigenvalues), eigs, rtol=1e-12, atol=1e-10)
        assert np.isclose(eigs[-1]/eigs[0], 1/np.tan(np.pi/(2*(n-1)))**2, rtol=1e-12)
        checks[name+'_sine_eigenbasis_relative_error'] = float(mode_error)
        checks[name+'_smallest_eigenvalue'] = float(eigs[0])
        checks[name+'_condition_number'] = float(eigs[-1]/eigs[0])
        # Exact central differences for this quadratic in each coordinate.
        x = np.linspace(0, 1, n)
        X, Y = np.meshgrid(x, x, indexing='ij')
        V = X*(1-X)*Y*(1-Y)
        forcing = 2*mux*Y*(1-Y) + 2*X*(1-X)
        stencil_error = np.max(np.abs((A@V.ravel())[intNodes]-forcing.ravel()[intNodes]))
        assert stencil_error < 1e-12
        checks[name+'_polynomial_stencil_max_error'] = float(stencil_error)
        b = np.array([source_function(k, n) for k in intNodes])
        assert np.array_equal(b, b_reference)
        assert np.allclose(Q.T@b, projections, rtol=0, atol=1e-14)
        data = np.load(ROOT/'results'/(name+'.npz'))
        u = data['u'].ravel()
        exact_discrete = sp.sparse.linalg.spsolve(B, b)
        difference = float(np.max(np.abs(u[intNodes]-exact_discrete)))
        assert difference < 1e-8
        assert np.all(u[extNodes]==0)
        history = data['residuals']
        assert summary['cg'][name]['info'] == 0
        assert history[-1] <= 1e-6 and history[-2] > 1e-6
        assert history.size-1 == summary['cg'][name]['iterations']
        assert np.linalg.norm(b-B@u[intNodes]) <= 1e-6
        checks[name+'_cg_direct_max_difference'] = difference
        residual = laplaceF(sp.sparse.csc_array(u[:, None]), A, n)
        assert sp.sparse.linalg.norm(residual) <= 1e-6

    # Check moving the repeated assignment outside the brief's source loop.
    A = laplacianMatrix(.1, 1., n)
    u = sp.sparse.csc_array(rng.uniform(size=(n*n, 1)))
    Fu = sp.sparse.lil_array((n*n, 1))
    literal = sp.sparse.lil_array((n*n, 1))
    Au = A[intNodes, :] @ u
    for k in intNodes:
        Fu[k, 0] = source_function(k, n)
        literal[intNodes] = Au - Fu[intNodes]
    literal[extNodes] = u[extNodes]
    assert sp.sparse.linalg.norm(literal.tocsc()-laplaceF(u, A, n)) == 0
    checks['fixed_source_projections_in_common_sine_basis'] = True
    checks['brief_source_loop_residual_equivalence'] = True
    checks['all_passed'] = True
    (ROOT/'results'/'validation.json').write_text(json.dumps(checks, indent=2)+'\n')
    print(json.dumps(checks, indent=2))


if __name__ == '__main__':
    validate()
