"""Reproduce the coursework outputs, figures and report number macros."""
from pathlib import Path
import csv
import json
import platform
import numpy as np
import scipy
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import cm
from burgers import burgersModel
from diffusion import diffusionSolver

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / 'results'
FIGURES = ROOT / 'answers' / 'figures'


def write_json(path, value):
    path.write_text(json.dumps(value, indent=2, allow_nan=False) + '\n')


def save_figure(fig, name):
    fig.savefig(FIGURES / (name + '.pdf'), bbox_inches='tight')
    fig.savefig(ROOT / 'build' / (name + '.png'), dpi=180,
                bbox_inches='tight')
    plt.close(fig)


def run():
    RESULTS.mkdir(exist_ok=True)
    FIGURES.mkdir(parents=True, exist_ok=True)
    (ROOT / 'build').mkdir(exist_ok=True)
    plt.rcParams.update({'font.size': 10, 'axes.labelsize': 11,
                         'legend.fontsize': 9, 'savefig.dpi': 300})
    summary = {'environment': {'python': platform.python_version(),
                              'numpy': np.__version__,
                              'scipy': scipy.__version__,
                              'matplotlib': matplotlib.__version__},
               'newton': {}, 'cg': {}, 'diagnostics': {}}
    cases = [('up100', 100, .01, False), ('up101', 101, .01, False),
             ('down100', 100, .01, True), ('down_low', 100, .001, True),
             ('up_low', 100, .001, False)]
    runs = {}
    for name, m, nu, down in cases:
        r = burgersModel(.01, 100, m, nu, downwind=down)
        runs[name] = r
        data = dict(sols=r['sols'], counts=np.array(r['counts']))
        if not r['converged']:
            data['failed_iterate'] = r['failed_iterate']
        np.savez(RESULTS / (name + '.npz'), **data)
        write_json(RESULTS / (name + '_newton_history.json'), r['residuals'])
        entry = dict(m=m, h=1/(m-1), nu=nu, dt=.01, T_requested=1.,
                     convection='downwind' if down else 'upwind',
                     tol=1e-6, maxk=10, fd_increment=1e-7,
                     converged=r['converged'], failed_step=r['failed_step'],
                     completed_steps=r['sols'].shape[0]-1,
                     total_updates=sum(r['counts']),
                     min_updates=min(r['counts']), max_updates=max(r['counts']),
                     p0=float(r['sols'][0].mean()),
                     p1=float(r['sols'][-1].mean()) if r['converged'] else None,
                     speed=float(r['sols'][-1].mean()-r['sols'][0].mean())
                     if r['converged'] else None,
                     max_final_residual=max(hist[-1] for hist in r['residuals']),
                     last_residual=r['residuals'][-1][-1],
                     initial_residual=r['residuals'][0][0],
                     first_update_residual=r['residuals'][0][1],
                     failed_time=r['failed_step']*.01 if r['failed_step'] else None,
                     min_value=float(r['sols'].min()),
                     max_value=float(r['sols'].max()))
        summary['newton'][name] = entry
        with (RESULTS / (name + '_steps.csv')).open('w') as f:
            writer = csv.writer(f)
            writer.writerow(['step', 'time', 'updates', 'final_residual',
                             'accepted'])
            for k, (count, hist) in enumerate(zip(r['counts'], r['residuals'])):
                writer.writerow([k+1, (k+1)*.01, count, hist[-1],
                                 hist[-1] <= 1e-6])
        print(name, entry['converged'], entry['total_updates'],
              entry['speed'], flush=True)

    # Separate diagnostics change only the iteration cap, not the scheme.
    for cap in [11, 100]:
        r = burgersModel(.01, 100, 100, .001, downwind=True, maxk=cap)
        summary['diagnostics'][f'down_low_cap{cap}'] = dict(
            converged=r['converged'], failed_step=r['failed_step'],
            total_updates=sum(r['counts']), last_residual=r['residuals'][-1][-1])
        write_json(RESULTS / f'down_low_cap{cap}_history.json', r['residuals'])

    fig, ax = plt.subplots(figsize=(6.4, 3.5), layout='constrained')
    x = np.linspace(0, 1, 100)
    ax.plot(x, runs['up100']['sols'][0, :, 0], '--', color='0.5',
            label=r'$t=0$')
    ax.plot(x, runs['up100']['sols'][-1, :, 0], color='C0',
            label=r'$t=1$, upwind')
    ax.plot([0, 1], [1, 0], 'ko', ms=4, label='Boundary values')
    ax.set(xlabel=r'$x$', ylabel=r'$u(x,t)$', xlim=(0, 1), ylim=(-.04, 1.06))
    ax.legend(loc='upper right')
    save_figure(fig, 'burgers_upwind')

    fig, ax = plt.subplots(figsize=(6.4, 3.5), layout='constrained')
    for name, label, style in [
            ('up100', r'Upwind, $\nu=0.01$', '-'),
            ('down100', r'Downwind, $\nu=0.01$', '--'),
            ('up_low', r'Upwind, $\nu=0.001$', '-.')]:
        ax.plot(x, runs[name]['sols'][-1, :, 0], style, label=label)
    ax.set(xlabel=r'$x$', ylabel=r'$u(x,1)$', xlim=(0, 1), ylim=(-.04, 1.06))
    ax.legend(loc='lower left')
    save_figure(fig, 'burgers_comparison')

    fig, ax = plt.subplots(figsize=(6.4, 3.1), layout='constrained')
    history = runs['down_low']['residuals'][0]
    ax.semilogy(range(len(history)), history, 'o-', ms=4,
                label=r'Downwind, $\nu=0.001$, first time step')
    ax.axhline(1e-6, color='0.4', ls=':', label=r'Tolerance $10^{-6}$')
    ax.set(xlabel='Newton update number (0 is initial guess)',
           ylabel=r'$\|F\|_2$', xticks=range(0, 11, 2))
    ax.legend(loc='center right')
    save_figure(fig, 'downwind_failure')

    cg_runs = []
    for name, mux in [('iso', 1.), ('aniso01', .1), ('aniso001', .01)]:
        r = diffusionSolver(mux, 1.)
        cg_runs.append(r)
        u = r['u'].reshape(r['n'], r['n'])
        np.savez(RESULTS / (name + '.npz'), u=u,
                 residuals=np.array(r['residuals']))
        i, j = np.unravel_index(np.argmax(u), u.shape)
        summary['cg'][name] = dict(mux=mux, muy=1., h=.05, n=r['n'],
                                  interior_unknowns=r['b'].size,
                                  total_nodes=r['n']**2,
                                  boundary_nodes=r['n']**2-r['b'].size,
                                  maxiter=10*r['b'].size,
                                  source_nodes=int(r['b'].sum()),
                                  rtol=0., atol=1e-6, info=int(r['info']),
                                  iterations=r['iterations'],
                                  initial_residual=r['residuals'][0],
                                  penultimate_residual=r['residuals'][-2],
                                  final_residual=r['residuals'][-1],
                                  max_u=float(u.max()),
                                  max_location=[i/(r['n']-1), j/(r['n']-1)])
        np.savetxt(RESULTS / (name + '_cg.csv'),
                   np.column_stack((np.arange(len(r['residuals'])), r['residuals'])),
                   delimiter=',', header='iteration,residual_norm', comments='')
        print(name, r['iterations'], r['residuals'][-1], flush=True)

    def surface(ax, r, mux, vmax):
        coord = np.linspace(0, 1, r['n'])
        X, Y = np.meshgrid(coord, coord, indexing='ij')
        surf = ax.plot_surface(X, Y, r['u'].reshape(r['n'], r['n']),
                               cmap=cm.coolwarm, vmin=0, vmax=vmax,
                               linewidth=0, antialiased=False, rasterized=True)
        ax.set(xlabel=r'$x$', ylabel=r'$y$', zlabel=r'$u(x,y)$',
               xlim=(0, 1), ylim=(0, 1), zlim=(0, vmax),
               title=rf'$\mu_x={mux:g},\ \mu_y=1$')
        ax.set_box_aspect((1, 1, .65))
        ax.view_init(elev=27, azim=-55)
        ax.set_xticks([0, .5, 1])
        ax.set_yticks([0, .5, 1])
        ax.set_yticklabels(['', '0.5', '1.0'])
        ax.tick_params(labelsize=10, pad=1)
        ax.zaxis.set_major_locator(plt.MaxNLocator(4))
        return surf

    vmax = .036
    fig, ax = plt.subplots(figsize=(6.2, 4.2),
                           subplot_kw={'projection': '3d'})
    surf = surface(ax, cg_runs[0], 1., vmax)
    fig.colorbar(surf, ax=ax, shrink=.65, pad=.12, label=r'$u(x,y)$')
    fig.subplots_adjust(left=0, right=.85, bottom=.02, top=.92)
    save_figure(fig, 'diffusion_isotropic')

    fig = plt.figure(figsize=(6.6, 8.2))
    axes = [fig.add_axes([.02, bottom, .76, .45], projection='3d')
            for bottom in [.52, .03]]
    for ax, r, mux in zip(axes, cg_runs[1:], [.1, .01]):
        surf = surface(ax, r, mux, vmax)
        ax.set_xlabel(r'$x$', fontsize=12)
        ax.set_ylabel(r'$y$', fontsize=12)
        ax.set_zlabel(r'$u(x,y)$', fontsize=12, labelpad=8)
        ax.tick_params(labelsize=11)
        ax.set_title(rf'$\mu_x={mux:g},\ \mu_y=1$', fontsize=13, pad=6)
    cax = fig.add_axes([.88, .20, .025, .60])
    colorbar = fig.colorbar(surf, cax=cax)
    colorbar.set_label(r'$u(x,y)$', fontsize=12)
    colorbar.ax.tick_params(labelsize=11)
    save_figure(fig, 'diffusion_anisotropic')

    fig, ax = plt.subplots(figsize=(6.4, 3.2), layout='constrained')
    for r, mux in zip(cg_runs, [1., .1, .01]):
        ax.semilogy(np.arange(len(r['residuals'])), r['residuals'],
                    label=rf'$\mu_x={mux:g}$')
    ax.axhline(1e-6, color='0.4', ls=':', label='Tolerance')
    ax.set(xlabel='CG update number (0 is initial guess)',
           ylabel=r'$\|b-A_{\mathrm{int}}u\|_2$')
    ax.legend()
    save_figure(fig, 'cg_residuals')
    write_json(RESULTS / 'summary.json', summary)
    # Tie the saved numerical inputs and figures to this execution.
    import hashlib
    artifacts = list(RESULTS.glob('*.npz')) + list(RESULTS.glob('*_history.json'))
    artifacts += list(RESULTS.glob('*_steps.csv')) + list(RESULTS.glob('*_cg.csv'))
    artifacts += [RESULTS/'summary.json'] + list(FIGURES.glob('*.pdf'))
    write_json(RESULTS/'experiment_artifacts.json', {
        str(path.relative_to(ROOT)): hashlib.sha256(path.read_bytes()).hexdigest()
        for path in sorted(artifacts)})


if __name__ == '__main__':
    run()
