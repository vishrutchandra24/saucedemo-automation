"""Load test cases from CSV, JSON or Excel, picked by file extension.

Every row needs a `case_id` column. An optional `run` column works like
the run switch in a UFT data table: rows marked N / no / false / 0 are skipped.
"""
import csv
import json
from pathlib import Path

import pytest

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
OFF_VALUES = {"n", "no", "false", "0", "off"}


def _read_csv(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def _read_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def _read_excel(path):
    from openpyxl import load_workbook

    sheet = load_workbook(path, read_only=True).active
    rows = list(sheet.iter_rows(values_only=True))
    headers = [str(h) for h in rows[0]]
    return [
        {h: ("" if v is None else v) for h, v in zip(headers, row)}
        for row in rows[1:]
        if any(v is not None for v in row)
    ]


READERS = {".csv": _read_csv, ".json": _read_json, ".xlsx": _read_excel}


def load_cases(filename):
    """Return the enabled rows of a data file as a list of dicts."""
    path = DATA_DIR / filename
    reader = READERS.get(path.suffix.lower())
    if reader is None:
        raise ValueError(f"Unsupported data file type: {path.suffix}")
    rows = reader(path)
    return [r for r in rows if str(r.get("run", "Y")).strip().lower() not in OFF_VALUES]


def as_params(filename):
    """Turn a data file into pytest params, each named by its case_id."""
    return [pytest.param(row, id=str(row["case_id"])) for row in load_cases(filename)]
