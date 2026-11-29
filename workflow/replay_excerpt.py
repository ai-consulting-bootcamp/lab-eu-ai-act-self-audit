"""Replay an approved-field excerpt in SQLite and verify its Excel projection."""
import argparse
import json
import sqlite3
from pathlib import Path

from openpyxl import Workbook, load_workbook


def replay(input_path, workbook_path):
    excerpt = json.loads(input_path.read_text(encoding="utf-8"))
    approval = excerpt["approval_excerpt"]
    version = approval["approved_version"]
    revision = approval["saved_revision"]
    source = excerpt["source"]["name"]
    observations = excerpt["observations"]

    with sqlite3.connect(":memory:") as database:
        database.executescript("""
            CREATE TABLE approved_version (
                version INTEGER PRIMARY KEY, revision INTEGER, source TEXT
            );
            CREATE TABLE approved_field (
                version INTEGER REFERENCES approved_version(version),
                name TEXT,
                source_text TEXT,
                PRIMARY KEY (version, name)
            );
        """)
        database.execute("PRAGMA foreign_keys = ON")
        database.execute("INSERT INTO approved_version VALUES (?, ?, ?)",
                         (version, revision, source))
        for field in approval["fields"]:
            observation = observations[field["evidence_index"]]
            if observation["kind"] != "technical":
                raise ValueError("Approved field requires technical evidence")
            database.execute("INSERT INTO approved_field VALUES (?, ?, ?)",
                             (version, field["name"], observation["source_text"]))
        database.commit()

        rows = database.execute("""
            SELECT record.version, record.revision, record.source,
                   field.name, field.source_text
            FROM approved_version AS record
            JOIN approved_field AS field USING (version)
            WHERE record.version = ?
            ORDER BY field.name
        """, (version,)).fetchall()
        database_query = database.execute(
            "SELECT 1 FROM approved_version WHERE version = ?", (version + 1,)
        ).fetchone()
        if not rows or database_query is not None:
            raise RuntimeError("Approved-version readback check failed")

    header = ("Approved version", "Saved revision", "Source", "Approved field",
              "Source evidence excerpt")
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Approved excerpt"
    for row in [header, *rows]:
        sheet.append(row)
        for cell in sheet[sheet.max_row]:
            if isinstance(cell.value, str):
                cell.data_type = "s"
    workbook.save(workbook_path)

    reopened = load_workbook(workbook_path, read_only=True)
    try:
        if list(reopened[sheet.title].values) != [header, *rows]:
            raise RuntimeError("Workbook rows differ from the database readback")
    finally:
        reopened.close()

    return {
        "scope": "Local replay using a recorded excerpt",
        "database": "SQLite in memory",
        "rows": [dict(zip(header, row)) for row in rows],
        "workbook": workbook_path.name,
        "workbook_rows_match_database_query": True,
        "next_version_absent": True,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("workbook", type=Path)
    args = parser.parse_args()
    print(json.dumps(replay(args.input, args.workbook), indent=2))
