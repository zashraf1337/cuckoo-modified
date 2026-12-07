# Copyright (C) 2017 Cuckoo Foundation.
# See 'docs/LICENSE' for copying permission.

"""Export an HTML report to another format (pdf, png) with wkhtmltopdf/wkhtmltoimage."""

import os
import subprocess

from bottle import request, route, static_file

CUCKOO_ROOT = os.path.join(os.path.abspath(os.path.dirname(__file__)), "..")


@route("/tasks/<task_id:int>/report/export")
def export_report(task_id):
    fmt = request.query.get("format", "pdf")
    src = os.path.join(CUCKOO_ROOT, "storage", "analyses", str(task_id), "reports", "report.html")
    out = "/tmp/report-%d.%s" % (task_id, fmt)
    tool = "wkhtmltopdf" if fmt == "pdf" else "wkhtmltoimage"
    subprocess.check_call("%s %s %s" % (tool, src, out), shell=True)
    return static_file(os.path.basename(out), root="/tmp", download=True)
