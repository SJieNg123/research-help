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
3. Use vector PDF unless the user specifies another file type or filename extension. For raster output, use the requested DPI first. Otherwise check the selected styles in order, with later values overriding earlier ones. Use an explicit numeric `savefig.dpi`, then a style's `figure.dpi` if the save setting is absent or `figure`. If neither sets a number, use 600 dpi for line art and 300 dpi for other images. Pass the chosen DPI to `savefig` explicitly. Check the saved pixel dimensions against any minimum at publication size and report shortfalls.
4. Keep the preset size by default. For single or double column plots, use the supplied width or the target template's column or text width. Ask if the required width is unknown. Set `figsize` in inches, adjust height and check the saved page size. For an exact width, set `savefig.bbox` to `None` inside the style context so automatic cropping cannot change it.
5. If the LaTeX executable, format or a dependency is missing, report the specific diagnostic and retry once with `no-latex` after the publication style. Preserve the original error if recovery fails. Surface invalid labels, syntax errors and unknown failures for correction. Never silently change mathematical meaning.
6. For PDF output with native Matplotlib text, set `pdf.fonttype` to 42 inside the local context. Inspect the exported PDF with `pdffonts` or equivalent when available. Report actual font names, types and embedding, including any Type 3 or unembedded fonts. If inspection is unavailable, mark the result unverified. A setting alone cannot verify the output.

## Workflow

1. Inspect the source, units, groups and repeated observations. Preserve raw data. Never invent values, silently aggregate, remove outliers, smooth or interpolate. Keep individual observations or ask how to summarize them if the choice affects interpretation.
2. For summaries, record the grouping, statistic, sample size and independent unit. Define any error bars, including the method and level for confidence intervals. If the definition is missing, ask before adding bars. Report transformations and uncertainty definitions with the figure.
3. Use a local style context. Check the effective style cycle against the number of series. Add distinct markers or extend the cycle before encodings repeat. Check that series remain distinguishable in grayscale.
4. Save a reproducible Python script alongside the figure. Run it and inspect the rendered figure at publication size. Check source values, dimensions, axis labels, units, legend and clipping. Correct any issues before delivery.
5. Return both paths, style, dimensions, format, statistical choices, any fallback reason and font or resolution checks.

## Example

This example uses the default width. For an IEEE template with a 3.5 inch column and a 7.16 inch text area, use `plot(3.5)` for one column or `plot(7.16)` for two. Check the actual template before choosing either width. For a raster example use `plot(3.5, "line.png")`. Inspect the saved file in either case.

```python
from shutil import which

import matplotlib.pyplot as plt
import scienceplots

styles = ["science", "ieee"]


def raster_dpi(styles, line_art=True):
    settings = {}
    for name in styles:
        settings.update(plt.style.library[name])
    dpi = settings.get("savefig.dpi", "figure")
    if dpi == "figure":
        return settings.get("figure.dpi", 600 if line_art else 300)
    return dpi


def render(width, output, native=False):
    active = styles + (["no-latex"] if native else [])
    with plt.style.context(active):
        if not plt.rcParams["text.usetex"]:
            plt.rcParams["pdf.fonttype"] = 42
        size = None
        if width is not None:
            w, h = plt.rcParams["figure.figsize"]
            size = (width, h * width / w)
            plt.rcParams["savefig.bbox"] = None
        fig, ax = plt.subplots(figsize=size)
        try:
            ax.plot([1, 2, 3, 4], [1, 4, 9, 16], label="Quadratic")
            ax.set_xlabel("Time (s)")
            ax.set_ylabel("Amplitude (V)")
            ax.legend()
            fig.tight_layout()
            if output.lower().endswith((".png", ".jpg", ".jpeg", ".tif", ".tiff", ".webp")):
                fig.savefig(output, dpi=raster_dpi(active))
            else:
                fig.savefig(output)
        finally:
            plt.close(fig)


def missing_dependency(exc):
    for line in str(exc).splitlines():
        msg = line.lower()
        if "missing cm-super package" in msg:
            return "Missing cm-super package (type1ec.sty)."
        if ("can't find the format file" in msg
                or ("latex error: file" in msg and "not found" in msg)
                or ("could not be found" in msg and ("latex" in msg or "dvipng" in msg))):
            return line.strip().rstrip(".") + "."
    return None


def plot(width=None, output="ieee_figure.pdf"):
    if which("latex") is None:
        print("LaTeX executable missing. Using native Matplotlib text.")
        return render(width, output, native=True)
    try:
        render(width, output)
    except RuntimeError as exc:
        reason = missing_dependency(exc)
        if not reason:
            raise
        print(reason, "Using native Matplotlib text.")
        render(width, output, native=True)


if __name__ == "__main__":
    plot()
```
