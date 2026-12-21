---
name: make-fig
description: Create or revise scientific plots for research papers from data or equations using Matplotlib and SciencePlots. Use for /make-fig, publication figures, and requests to plot experimental results. Default to IEEE style and vector PDF.
---

# Scientific figures

## Invocation

Accept a data source or equation and a plain language description. Examples:

```text
/make-fig results.csv plot latency_ms against clients by method
/make-fig results.csv plot latency_ms against clients by method as latency.png
/make-fig plot y = x² for x from 0 to 4 in Nature style as curve.svg
```

Treat publication style and file type independently.

1. Always use Matplotlib with SciencePlots. Import scienceplots to register the styles. If needed, install both in the project environment with `python -m pip install matplotlib SciencePlots`. If unavailable, report the dependency issue.
2. Start with `['science', 'ieee']`. If the user names another SciencePlots style, replace `'ieee'` with that style. For plain SciencePlots use `['science']`. If a requested venue has no preset, use `'science'` with supplied venue settings or ask for the missing specifications.
3. Use vector PDF unless the user specifies another file type or filename extension. For raster output use 300 dpi unless specified otherwise.
4. If LaTeX is absent or its dependencies prevent rendering, append `'no-latex'` last and render again. Keep the selected publication style.

## Workflow

1. Inspect the input. Use the requested variables, units, grouping and statistics. Ask if a missing detail changes the interpretation. Never substitute example data for missing measurements.
2. Save a reproducible Python script alongside the figure. Use a local style context for each plot. Keep the preset dimensions unless the user requests a different size.
3. Run the script and inspect the rendered figure at publication size. Check values against the source, axis labels, units, legend placement, clipping and grayscale readability. Correct any issues before delivery.
4. Return the figure and script paths. State the style, file type and any LaTeX fallback.

## Example

```python
import matplotlib.pyplot as plt
import scienceplots

styles = ['science', 'ieee']

def render(styles):
    with plt.style.context(styles):
        fig, ax = plt.subplots()
        try:
            ax.plot([1, 2, 3, 4], [1, 4, 9, 16], label='Quadratic')
            ax.set_xlabel('Time (s)')
            ax.set_ylabel('Amplitude (V)')
            ax.legend()
            fig.tight_layout()
            fig.savefig('ieee_figure.pdf')
        finally:
            plt.close(fig)

try:
    render(styles)
except RuntimeError as exc:
    if 'latex' not in str(exc).lower() and 'dvipng' not in str(exc).lower():
        raise
    print('LaTeX unavailable. Using no-latex.')
    render([*styles, 'no-latex'])
```
