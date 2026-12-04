"""LMS helper MCP server (read-only). Part of the LMS homework lab.

Run:   python lms_server.py        (starts a stdio MCP server)
Needs: pip install mcp             and the file lms_activity.csv in the same folder.
"""
import csv, os
from datetime import date

try:
    from mcp.server.mcpserver import MCPServer        # mcp 2.x
    mcp = MCPServer("lms-helper")
except ImportError:
    from mcp.server.fastmcp import FastMCP            # mcp 1.x
    mcp = FastMCP("lms-helper")

TODAY = date(2026, 12, 10)                            # fixed so results are repeatable
DUE = {"A1": date(2026, 9, 15), "A2": date(2026, 10, 6), "A3": date(2026, 11, 3), "A4": date(2026, 12, 15)}
HERE = os.path.dirname(os.path.abspath(__file__))

def _rows():
    with open(os.path.join(HERE, "lms_activity.csv"), newline="") as f:
        return list(csv.DictReader(f))

def _missing(row):
    return [a for a in ("A1", "A2", "A3") if row[a + "_status"] == "missing"]


@mcp.tool()
def get_student_status(student_id: str) -> dict:
    """Status of one student: days since last LMS login and each assignment's status and score."""
    for r in _rows():
        if r["student_id"] == student_id.strip().upper():
            return {"student_id": r["student_id"], "last_login_days_ago": int(r["last_login_days_ago"]),
                    "assignments": {a: {"status": r[a + "_status"], "score": r.get(a + "_score") or None} for a in DUE},
                    "missing": _missing(r)}
    raise ValueError("no such student: " + student_id)


@mcp.tool()
def find_at_risk(inactive_days: int, missing_count: int) -> list:
    """Students who have not logged in for inactive_days days or more, OR have missing_count or more missing assignments."""
    out = []
    for r in _rows():
        miss = _missing(r)
        if int(r["last_login_days_ago"]) >= inactive_days or len(miss) >= missing_count:
            out.append({"student_id": r["student_id"], "last_login_days_ago": int(r["last_login_days_ago"]), "missing": miss})
    return out


@mcp.tool()
def upcoming_deadlines() -> list:
    """Assignments due today or later, with the number of days left."""
    return [{"assignment": a, "due": d.isoformat(), "days_left": (d - TODAY).days} for a, d in DUE.items() if d >= TODAY]


if __name__ == "__main__":
    mcp.run()
