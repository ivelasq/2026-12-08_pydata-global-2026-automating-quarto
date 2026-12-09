from contextlib import chdir
from pathlib import Path

import polars as pl
from quarto import render

REPORT_DIR = Path("report-steps")

polling_places = pl.read_csv("data/geocoded_polling_places.csv")

polling_places_reports = (
    polling_places.select("state")
    .unique(maintain_order=True)
    .head(5)
    .with_columns(
        output_file=(
            pl.col("state").str.to_lowercase().str.replace_all(" ", "-")
            + "-polling-places.html"
        ),
    )
)

for row in polling_places_reports.iter_rows(named=True):
    # Quarto resolves output_file and support files relative to the cwd,
    # so render from the .qmd's folder.
    with chdir(REPORT_DIR):
        render(
            input="step04.qmd",
            execute_params={"state": row["state"]},
            output_file=row["output_file"],
        )
