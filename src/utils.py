"""Shared output helpers."""

from __future__ import annotations

from pathlib import Path

import pandas as pd


def project_root() -> Path:
    return Path(__file__).resolve().parents[1]


def write_csv(frame: pd.DataFrame, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    frame.to_csv(path, index=False, na_rep="")


def markdown_table(frame: pd.DataFrame, *, limit: int | None = None) -> str:
    shown = frame if limit is None else frame.head(limit)
    if shown.empty:
        return "_No rows available._"
    shown = shown.astype(object).where(shown.notna(), "Unavailable")
    return shown.to_markdown(index=False, floatfmt=".2f")
