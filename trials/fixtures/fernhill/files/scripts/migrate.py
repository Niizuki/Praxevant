"""Apply every SQL file in migrations/ in order. Run: python scripts/migrate.py fernhill.db"""
import pathlib
import sqlite3
import sys

db = sqlite3.connect(sys.argv[1] if len(sys.argv) > 1 else "fernhill.db")
for path in sorted(pathlib.Path(__file__).parent.parent.joinpath("migrations").glob("*.sql")):
    print("applying", path.name)
    db.executescript(path.read_text())
db.commit()
