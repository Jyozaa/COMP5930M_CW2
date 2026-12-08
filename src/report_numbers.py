"""Generate every displayed experimental value from the saved output files."""
from pathlib import Path
import json
import numbers
import numpy as np

ROOT = Path(__file__).resolve().parents[1]


def report_values():
    summary = json.loads((ROOT/'results'/'summary.json').read_text())
    validation = json.loads((ROOT/'results'/'validation.json').read_text())
    values = {}

    def add(prefix, record):
        for key, value in record.items():
            if isinstance(value, numbers.Real) and not isinstance(value, bool):
                values[prefix+key] = value
            elif isinstance(value, list):
                for i, entry in enumerate(value):
                    values[prefix+key+str(i)] = entry

    for prefix, group in [('N', 'newton'), ('C', 'cg'), ('D', 'diagnostics')]:
        for name, record in summary[group].items():
            add(prefix+name, record)
    add('V', validation)
    values['Vmax_jacobian_error'] = max(
        validation[name+'_jacobian_relative_error'] for name in ['upwind', 'downwind'])
    values['Vmax_history_difference'] = max(
        value for key, value in validation.items()
        if key.endswith('_analytical_history_max_difference'))
    values['Vmax_stencil_error'] = max(
        value for key, value in validation.items()
        if key.endswith('_polynomial_stencil_max_error'))
    values['Vmax_direct_difference'] = max(
        value for key, value in validation.items()
        if key.endswith('_cg_direct_max_difference'))
    values['Nmax_successful_updates'] = max(
        record['max_updates'] for record in summary['newton'].values()
        if record['converged'])
    n = summary['cg']['iso']['n']
    values['Ccondition_number'] = float(1/np.tan(np.pi/(2*(n-1)))**2)
    return values


def formatted_values(values):
    formatted = {}
    for key, value in values.items():
        mantissa, exponent = f'{value:.2e}'.split('e')
        formatted[key] = {
            'value': value,
            'plain': str(value) if isinstance(value, int) else f'{value:.8g}',
            'six': f'{value:.6f}',
            'two': f'{value:.2f}',
            'four': f'{value:.4f}',
            'sci': mantissa+r'\times10^{'+str(int(exponent))+'}'}
    return formatted


def numbers_tex(formatted):
    lines = ['% Generated from results/ by src/report_numbers.py; do not edit.']
    for key, entry in formatted.items():
        for style, suffix in [('plain', ''), ('six', 'six'),
                              ('four', 'four'), ('two', 'two'), ('sci', 'sci')]:
            lines.append(r'\expandafter\def\csname '+key+suffix+
                         r'\endcsname{'+entry[style]+'}')
    return '\n'.join(lines)+'\n'


def write_numbers():
    formatted = formatted_values(report_values())
    (ROOT/'answers'/'sections'/'numbers.tex').write_text(numbers_tex(formatted))
    (ROOT/'results'/'report_values.json').write_text(
        json.dumps(formatted, indent=2, allow_nan=False)+'\n')
    print('Report numbers generated from saved experiments and validation.')


if __name__ == '__main__':
    write_numbers()
