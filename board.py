"""Shared view. Pass overdue_ids to enable the optional overdue column and count."""
from html import escape

STYLE = """
*{box-sizing:border-box}body{margin:0;background:#f0f5fa;color:#142e47;font:16px/1.5 system-ui,sans-serif}
main{width:min(1020px,94%);margin:5vh auto}header{background:#004b87;color:white;padding:26px 32px;position:relative}
section{background:white;overflow:auto}h1{font-size:clamp(32px,5vw,45px);line-height:1.18;margin:8px 0 16px;letter-spacing:-1.6px}
small{display:block;font-size:13px;font-weight:bold;letter-spacing:1.4px}strong{font-variant-numeric:tabular-nums}
table{width:100%;text-align:left;border-collapse:collapse;white-space:nowrap}td,th{padding:16px;border-bottom:1px solid #dfe7ef}
th{background:#dcebf7;font-size:14px}td:first-child{color:#004b87;font-weight:bold}
mark{padding:4px 9px;background:#ffe5af;color:#713d00;font-weight:bold}footer{margin-top:15px;color:#49627a;font-size:14px}
"""


def render(tickets, as_of, overdue_ids=None):
    """Keep every row. None hides the feature. An empty set shows zero."""
    fields = ("id", "crane", "task", "due", "status")
    labels = ["Ticket", "Crane", "Service task", "Due", "Status"]
    opened = sum(t["status"] == "Open" for t in tickets)
    summary = f"{len(tickets)} tickets · {opened} open · {len(tickets)-opened} closed"
    if overdue_ids is not None:
        labels.append("Timing")
        summary += f" · {len(overdue_ids)} overdue"
    headings = "".join(f'<th scope="col">{label}</th>' for label in labels)
    rows = []
    for ticket in tickets:
        cells = "".join(f"<td>{escape(ticket[field])}</td>" for field in fields)
        if overdue_ids is not None:
            badge = "<mark>Overdue</mark>" if ticket["id"] in overdue_ids else "—"
            cells += f"<td>{badge}</td>"
        rows.append(f"<tr>{cells}</tr>")
    return f"""<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>CraneWatch | Service Ticket Dashboard</title><style>{STYLE}</style>
<main><header><small>SERVICE TICKET DASHBOARD &nbsp; / &nbsp; {as_of.isoformat()}</small>
<h1>CraneWatch</h1><strong>{summary}</strong></header>
<section><table><thead><tr>{headings}</tr></thead><tbody>{''.join(rows)}</tbody></table></section>
<footer>Training data only · Fictional tickets · Fixed report date · No live equipment connection</footer></main></html>"""
