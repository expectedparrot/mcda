from __future__ import annotations

from pathlib import Path

import typer

from .common import output
from mcda.core.errors import UserError

app = typer.Typer(no_args_is_help=True, add_completion=False)


@app.command("manual")
def manual(
    ctx: typer.Context,
    output_dir: Path = typer.Option(
        ..., "--output-dir", help="New directory for the MCDA companion book."
    ),
    pdf: bool = typer.Option(
        False, "--pdf", help="Compile with Pandoc, pdflatex and makeindex."
    ),
    sources_only: bool = typer.Option(
        False, "--sources-only", help="Export reading sources without analyses."
    ),
    with_edsl: bool = typer.Option(
        False, "--with-edsl", help="Add offline native EP import exercises."
    ),
) -> None:
    """Build the MCDA companion book and its reproducible worked examples."""
    from mcda.manual import build_manual

    if sources_only and with_edsl:
        raise UserError("--sources-only and --with-edsl cannot be combined.")
    try:
        result = build_manual(
            output_dir, pdf=pdf, sources_only=sources_only, with_edsl=with_edsl
        )
    except (ValueError, RuntimeError, OSError) as exc:
        raise UserError(
            str(exc),
            {
                "output_dir": str(output_dir),
                "recovery": "Inspect build-manifest.json, then choose a fresh output directory.",
            },
        ) from exc
    output(ctx, result, warnings=result.get("warnings", []))
