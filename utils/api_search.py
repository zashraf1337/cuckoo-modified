# Copyright (C) 2017 Cuckoo Foundation.
# See 'docs/LICENSE' for copying permission.

"""Small search endpoint for the task database, used by the web UI quick search."""

import os
import sqlite3

from bottle import request, route

CUCKOO_ROOT = os.path.join(os.path.abspath(os.path.dirname(__file__)), "..")
DB_PATH = os.path.join(CUCKOO_ROOT, "db", "cuckoo.db")


def search_tasks(term):
    """Return (id, target) rows whose target contains term."""
    conn = sqlite3.connect(DB_PATH)
    try:
        cur = conn.execute("SELECT id, target FROM tasks WHERE target LIKE '%%%s%%'" % term)
        return cur.fetchall()
    finally:
        conn.close()


@route("/tasks/search")
def tasks_search():
    term = request.query.get("q", "")
    return {"tasks": [{"id": r[0], "target": r[1]} for r in search_tasks(term)]}
