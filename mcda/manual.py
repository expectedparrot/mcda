"""Build the MCDA companion book in a new directory, independently of caller state."""

from __future__ import annotations

import importlib.metadata
import importlib.resources
import json
import platform
import re
import shutil
import subprocess
import time
from pathlib import Path

from mcda.manual_examples import (
    Runner,
    build_baseline,
    build_scenarios,
    digest,
    dump,
    listings,
)

EDITION = "2026-09-first-working-edition"


def copy_resources(source, target):
    target.mkdir(parents=True, exist_ok=True)
    for entry in source.iterdir():
        if entry.is_dir():
            copy_resources(entry, target / entry.name)
        elif not entry.name.startswith("."):
            (target / entry.name).write_bytes(entry.read_bytes())


def source_hashes():
    hashes = {}

    def visit(node, prefix="mcda"):
        for item in node.iterdir():
            if item.name == "__pycache__":
                continue
            key = f"{prefix}/{item.name}"
            if item.is_dir():
                visit(item, key)
            elif item.name.endswith((".py", ".md", ".json", ".bib", ".tex")):
                import hashlib

                hashes[key] = hashlib.sha256(item.read_bytes()).hexdigest()

    visit(importlib.resources.files("mcda"))
    return hashes


def compile_pdf(root, manifest):
    tools = ["pandoc", "pdflatex", "makeindex"]
    for tool in tools:
        if shutil.which(tool) is None:
            raise RuntimeError(
                f"PDF publication requires {tool}; install it or omit --pdf."
            )

    def run(argv, label):
        try:
            completed = subprocess.run(
                argv, cwd=root, text=True, capture_output=True, timeout=120, check=False
            )
        except subprocess.TimeoutExpired as exc:
            (root / "build-logs" / f"{label}.log").write_text(
                f"Timeout after 120 seconds: {exc}", encoding="utf-8"
            )
            raise RuntimeError(f"PDF tool timed out: {label}") from exc
        (root / "build-logs" / f"{label}.log").write_text(
            completed.stdout + "\n" + completed.stderr, encoding="utf-8"
        )
        if completed.returncode:
            raise RuntimeError(f"PDF tool failed: {label}; see build-logs/{label}.log.")
        return completed

    manifest["tools"] = {
        tool: run(
            [tool, "--version" if tool != "makeindex" else "-h"], f"{tool}-version"
        ).stdout.splitlines()[:2]
        for tool in tools
        if tool != "makeindex"
    }
    # Use the same expanded manuscript. PNG links are replaced with archived vector PDFs.
    md = (root / "manual.md").read_text()
    md = re.sub(
        r'<a id="([^"]+)"( data-unnumbered="true")?></a>\n\n(# [^\n]+)',
        lambda m: m.group(3)
        + " {#"
        + m.group(1)
        + (" .unnumbered" if m.group(2) else "")
        + "}",
        md,
    )
    md = re.sub(
        r'<a id="(fig-[^"]+)"></a>\n\n(!\[[^\n]+)',
        lambda m: m.group(2) + "{#" + m.group(1) + "}",
        md,
    )
    md = md.replace("<!-- appendices -->", r"\appendix")
    md = re.sub(r"(generated/figures/[^)]+)\.png", r"\1.pdf", md)
    md = md.replace("lang: en-US", "nocite: |\n  @*\nlang: en-US", 1)
    md = md.split("## Bibliography for text readers")[0]
    index_terms = {
        "decision": [
            "decision brief",
            "reference alternative",
            "preference relation",
            "Pareto dominance",
        ],
        "criteria": ["criterion", "direction", "rubric", "double counting"],
        "evidence": ["missing evidence", "abstention", "confidence"],
        "weights": [
            "swing weights",
            "hierarchy",
            "aggregation",
            "additive separability",
            "marginal tradeoff",
        ],
        "additive": ["weighted sum", "normalization", "compensation"],
        "thresholds": ["veto", "thresholds"],
        "outranking": ["concordance", "discordance", "credibility", "lambda cutoff"],
        "ranking": [
            "distillation",
            "cycle fallback",
            "incomparability",
            "mutual support",
        ],
        "perspectives": ["participants", "consensus"],
        "robustness": [
            "sensitivity analysis",
            "weight simplex",
            "analytical crossing",
            "expected utility",
        ],
        "assessments": ["EDSL", "provenance"],
        "recommendation": ["primary analysis", "report handoff"],
    }
    for anchor, terms in index_terms.items():
        md = re.sub(
            r"(^# [^\n]+\{#" + anchor + r"\}[^\n]*\n)",
            lambda m: m.group(1)
            + "\n"
            + "".join("\\index{" + term + "}" for term in terms)
            + "\n",
            md,
            flags=re.M,
        )
    md += "\n# Bibliography {.unnumbered #bibliography}\n\n::: {#refs}\n:::\n\n\\printindex\n"
    (root / "manual-pdf.md").write_text(md, encoding="utf-8")
    run(
        [
            "pandoc",
            "manual-pdf.md",
            "--standalone",
            "--number-sections",
            "--top-level-division=chapter",
            "--toc",
            "--listings",
            "--citeproc",
            "--bibliography=references.bib",
            "-V",
            "documentclass=book",
            "-V",
            "classoption=oneside",
            "-V",
            "fontsize=11pt",
            "-V",
            "geometry:margin=1in",
            "-H",
            "header.tex",
            "-o",
            "manual.tex",
        ],
        "pandoc",
    )
    visual_index = root / "generated" / "visualizations.json"
    if visual_index.exists():
        figures = json.loads(visual_index.read_text())["figures"]
        latex = (root / "manual.tex").read_text()
        if len(re.findall(r"\\caption(?:\[[^\]]*\])?\{", latex)) != len(figures) or any(
            "\\label{fig-" + figure["id"] + "}" not in latex for figure in figures
        ):
            raise RuntimeError(
                "PDF conversion lost a generated figure caption or label."
            )
    for n in range(3):
        run(
            [
                "pdflatex",
                "-no-shell-escape",
                "-interaction=nonstopmode",
                "-halt-on-error",
                "manual.tex",
            ],
            f"pdflatex-{n+1}",
        )
        if n == 0:
            run(["makeindex", "manual.idx"], "makeindex")
    log = (root / "manual.log").read_text(errors="replace")
    problems = [
        line
        for line in log.splitlines()
        if any(
            t in line
            for t in (
                "undefined references",
                "Citation",
                "Reference `",
                "not found",
                "Rerun to get",
            )
        )
    ]
    if problems:
        # Do not leave a failed publication looking like a current completed PDF.
        (root / "manual.pdf").rename(root / "build-logs" / "unverified-manual.pdf")
        raise RuntimeError("Unresolved PDF references: " + "; ".join(problems))
    manifest["pdf_diagnostics"] = {
        "overfull_boxes": re.findall(r"Overfull \\hbox.*", log),
        "references_resolved": True,
    }


def build_manual(output_dir: Path, *, pdf=False, sources_only=False, with_edsl=False):
    if sources_only and with_edsl:
        raise ValueError("--sources-only and --with-edsl cannot be combined.")
    root = output_dir.expanduser().absolute()
    if root.exists() or root.is_symlink():
        raise ValueError(
            f"Output directory already exists; nothing was changed: {root}"
        )
    root.mkdir(parents=True, exist_ok=False)
    start = time.perf_counter()
    manifest = {
        "schema_version": 1,
        "edition": EDITION,
        "status": "building",
        "package_version": importlib.metadata.version("mcda"),
        "python_version": platform.python_version(),
        "modes": {"pdf": pdf, "sources_only": sources_only, "with_edsl": with_edsl},
        "source_hashes": source_hashes(),
        "omissions": [],
        "dependencies": {},
    }
    runner = None
    try:
        for dep in (
            "numpy",
            "matplotlib",
            "typer",
            "click",
            *(["edsl"] if with_edsl else []),
        ):
            manifest["dependencies"][dep] = importlib.metadata.version(dep)
        git_root = Path(__file__).resolve().parent.parent
        if (git_root / ".git").exists():
            result = subprocess.run(
                ["git", "rev-parse", "HEAD"],
                cwd=git_root,
                text=True,
                capture_output=True,
                timeout=10,
            )
            manifest["source_revision"] = (
                result.stdout.strip() if result.returncode == 0 else None
            )
        else:
            manifest["source_revision"] = None
        copy_resources(
            importlib.resources.files("mcda").joinpath("manual_content"), root
        )
        (root / "build-logs").mkdir(exist_ok=True)
        dump(root / "build-manifest.json", manifest)
        case = json.loads((root / "fixtures" / "office-case.json").read_text())
        from mcda.manual_checks import validate_fixture

        validate_fixture(case)
        blocks = listings((root / "listings.md").read_text())
        inserts = {}
        if sources_only:
            manifest["omissions"] = [
                "study",
                "scenarios",
                "commands.json",
                "commands.jsonl",
                "commands.txt",
                "results.json",
                "checks.json",
                "generated numerical values and figures",
                "input-snapshots",
                "EDSL artifacts",
                "executed report memo",
            ]
        else:
            runner = Runner(root)
            build_baseline(runner, blocks, root / "study")
            build_scenarios(runner, blocks, case)
            from mcda.manual_checks import check_build

            check_build(runner, case)
            if with_edsl:
                from mcda.manual_edsl import build_edsl

                manifest["edsl"] = build_edsl(runner, blocks, case)
            else:
                manifest["omissions"].append(
                    "Optional EDSL walkthrough was not executed; use --with-edsl."
                )
            runner.finish()
            from mcda.manual_visuals import render

            inserts = render(runner, case)
            dump(
                root / "input-provenance.json",
                json.loads((root / "fixtures" / "provenance.json").read_text()),
            )
        for name, commands in blocks.items():
            import shlex

            inserts["listing:" + name] = (
                "```sh\n" + "\n".join(shlex.join(c) for c in commands) + "\n```"
            )
        inserts["status"] = (
            "**Source-only edition: analyses and numerical exhibits were not executed.**"
            if sources_only
            else "**Executed fictional teaching edition.** Numerical exhibits are generated from the saved CLI results."
        )
        inserts["edsl-status"] = (
            "**Optional EDSL exercises executed offline: 24/24 answers; three invalid packages rejected without changing performance.**"
            if with_edsl
            else "**Optional EDSL exercises not executed in this build.** Use `--with-edsl` to reproduce the native artifact walkthrough."
        )

        def expand(text):
            def substitute(match):
                key = match.group(1)
                if key in inserts:
                    return inserts[key]
                if sources_only and key.startswith(("value:", "table:", "figure:")):
                    return f"[Not executed in this edition: {key}]"
                raise ValueError(f"Unknown manuscript insert: {key}")

            return re.sub(r"\{\{([a-zA-Z0-9:_-]+)\}\}", substitute, text)

        chapters = sorted((root / "chapters").glob("*.md"))
        if not chapters:
            raise ValueError("No chapter sources found.")
        navigation = "\n".join(
            f"- [{m.group(1)}](#{m.group(2)})"
            for c in chapters
            for m in [re.search(r"^# (.+?) \{[^}]*#([^} ]+)\}", c.read_text())]
            if m
        )
        manuscript = (
            "---\ntitle: 'MCDA'\nsubtitle: 'Multiple-Criteria Decision Analysis in Practice'\nauthor: 'MCDA companion book'\ndate: 'First working edition · September 2026'\nlang: en-US\n---\n\n# Chapter navigation {.unnumbered #navigation}\n\n"
            + navigation
            + "\n\n"
            + "\n\n".join(expand(c.read_text()) for c in chapters)
        )
        # Real HTML anchors work in CommonMark/GitHub viewers; Pandoc's heading
        # attributes remain in the authored sources and are restored for PDF.
        manuscript = re.sub(
            r"^(# .+?) \{([^}\n]+)\}$",
            lambda m: '<a id="'
            + re.search(r"#([^ ]+)", m.group(2)).group(1)
            + ('" data-unnumbered="true' if ".unnumbered" in m.group(2) else "")
            + '"></a>\n\n'
            + m.group(1),
            manuscript,
            flags=re.M,
        )
        manuscript = re.sub(
            r"^(!\[[^\n]+)\{#(fig-[^}]+)\}$",
            lambda m: '<a id="' + m.group(2) + '"></a>\n\n' + m.group(1),
            manuscript,
            flags=re.M,
        )
        manuscript = manuscript.replace(r"\appendix", "<!-- appendices -->")
        (root / "manual.md").write_text(manuscript, encoding="utf-8")
        if not sources_only:
            memo = expand((root / "recommendation.md").read_text())
            (root / "writeup").mkdir(exist_ok=True)
            (root / "writeup" / "report.md").write_text(memo, encoding="utf-8")
        if pdf:
            compile_pdf(root, manifest)
        manifest["status"] = "complete"
        manifest["duration_seconds"] = time.perf_counter() - start
        manifest["word_count"] = len(re.findall(r"\b[\w'-]+\b", manuscript))
        manifest["command_count"] = len(runner.logs) if runner else 0
        manifest["analysis_count"] = len(runner.results) if runner else 0
        manifest["artifacts"] = {
            str(p.relative_to(root)): digest(p)
            for p in sorted(root.rglob("*"))
            if p.is_file()
            and p.name != "build-manifest.json"
            and "matplotlib-cache" not in p.parts
        }
        dump(root / "build-manifest.json", manifest)
    except Exception as exc:
        if (root / "manual.pdf").exists():
            (root / "build-logs").mkdir(exist_ok=True)
            (root / "manual.pdf").rename(root / "build-logs" / "unverified-manual.pdf")
        if runner:
            runner.finish()
        manifest.update(
            status="failed",
            error=str(exc),
            duration_seconds=time.perf_counter() - start,
        )
        dump(root / "build-manifest.json", manifest)
        raise
    return {
        "edition": EDITION,
        "status": "complete",
        "output_dir": str(root),
        "markdown": str(root / "manual.md"),
        "pdf": str(root / "manual.pdf") if pdf else None,
        "manifest": str(root / "build-manifest.json"),
        "modes": manifest["modes"],
        "versions": {
            "mcda": manifest["package_version"],
            "python": manifest["python_version"],
        },
        "analysis_count": manifest["analysis_count"],
        "duration_seconds": manifest["duration_seconds"],
        "warnings": (
            []
            if with_edsl
            else [
                {
                    "code": "edsl_not_executed",
                    "message": "Optional EDSL exercises were not executed in this build.",
                }
            ]
        ),
    }
