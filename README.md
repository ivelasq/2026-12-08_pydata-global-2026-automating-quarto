# Automating Repetitive Reports with Quarto

## 2026-12-09 PyData Global 2026

![](images/thumbnail.png)

[Link to slides](https://ivelasq-pydata-global-26.share.connect.posit.cloud)

## Abstract

Data science teams lose countless hours manually updating presentation decks, copying charts into emails, and struggling to share notebook outputs with non-technical stakeholders. Quarto bridges this gap by turning raw Python code and Jupyter workflows into publication-ready, fully automated reports, dashboards, and presentations.

In this session, you will learn how to build dynamic, reproducible documents directly from your Python scripts and notebooks using Quarto. Render parameterized reports on schedule or via CI/CD pipelines as new data arrives, generate high-impact PDFs, interactive HTML documents, and executive slide decks, and leverage your code without the clutter of raw code cells.

## Setup

The demo uses Python (polars, geopandas, plotnine, Great Tables) with the Quarto `jupyter` engine (`jupyter: python3`, the kernel from the uv environment).

1. Install [Positron](https://positron.posit.co/). If using VS Code, install [Quarto](https://quarto.org/docs/get-started/) (the `quarto-cli` Python package is also included in the environment).
2. Create the environment with [uv](https://docs.astral.sh/uv/):

   ```bash
   uv sync
   ```

## Steps

The demo builds up the report in four steps. Each step has a matching section in the slides (`index.qmd`) and a file in `report-steps/`.

| Step | Slide section | File |
|---|---|---|
| 1 | Build one state report | `report-steps/step01.qmd` |
| 2 | Loop over counties with `Markdown()` | `report-steps/step02.qmd` |
| 3 | Parameterize the state | `report-steps/step03.qmd` |
| 4 | Render every state in a loop | `report-steps/step04.qmd` (rendered by `report-steps/_params_render.py`) |

### Render

```bash
uv run quarto render index.qmd                                          # slides
uv run quarto render report-steps/step03.qmd -P state:California      # one report
uv run python report-steps/_params_render.py                           # step 4: five state reports
```

## Resources

### Positron

- [Positron Website](https://positron.posit.co)
- [Positron for RStudio Users: A Gentle Introduction](https://www.youtube.com/watch?v=2fOQzgkxi6g)

### Data

- [TidyTuesday](https://github.com/rfordatascience/tidytuesday)
- [@thedivtagguy's geocoding analysis](https://github.com/thedivtagguy/tidytuesday/tree/master/2024/week-03-polling-places/analysis)

### Quarto

- [Quarto.org](https://www.quarto.org)
- [Awesome Quarto GitHub Repo](https://github.com/mcanouil/awesome-quarto)

### Parameterization

- [From One Notebook to Many Reports: Parameterized reports with the jupyter engine](https://opensource.posit.co/blog/2025-07-24_parameterized-reports-python/) by Charlotte Wickham
