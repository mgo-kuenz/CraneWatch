# CraneWatch

**Service Ticket Dashboard**

CraneWatch shows six fictional crane service tickets, their status and their due dates. It reads a CSV file and generates a snapshot for 14 May 2026. There is no live connection to crane equipment.

In this Python workshop you will use an AI coding assistant to flag overdue tickets, test the date rules and document the dashboard.

## Clone the starter

Each learner needs a separate local clone. Use Git and Python 3.10 or later. No additional Python packages are needed.

Copy this HTTPS address into your Git client.

```text
https://github.com/mgo-kuenz/CraneWatch.git
```

- **GitHub Copilot app** — Next to Sessions, select **+** and **Clone repository**. Paste the address, choose a new local folder and open it. Use **This computer** and **Current checkout**.
- **Claude Desktop** — In GitHub Desktop choose **File → Clone repository → URL**, paste the address, choose a new folder and click **Clone**. Open the cloned folder in Claude Desktop under **Code**. Choose a local session and leave **Worktree** off.

Keep the same local folder for every exercise. No fork, push or pull request is needed. To repeat the exercise, clone again into another folder.

## Start

Open `tickets.csv` to see the sample records. Then ask your assistant to run the existing Python unit tests and run `report.py`. Open the newly generated `cranewatch.html` in a browser. The starting report shows 6 tickets, 4 open and 2 closed. Three baseline tests pass.

## Exercise

For 14 May 2026, flag a ticket only if it is Open and its due date is strictly earlier than the report date. Keep every row in CSV order. Pass the set of late IDs to the optional overdue_ids argument in board.render. Keep the date parameter usable on other days. Add tests for past, today, future and closed tickets. Write a short user guide.

## Files

- tickets.csv holds strings including ISO dates. report.py loads it and assembles the report.
- board.py owns the HTML layout. Leave it unchanged.
- test_report.py contains baseline tests. Add feature tests without removing these.
- verify.py is the independent final check. It should fail on the starter. Leave it unchanged.
- AGENTS.md contains shared team rules. CLAUDE.md imports it. The Copilot instruction file points to it.
- cranewatch.html is generated and ignored by Git. It can be opened by double-clicking.

## For the assistant

From this folder, use the installed Python 3 launcher to run, in order, `python -m unittest -v`, `python report.py`, then, only after implementation, `python verify.py`. Use `python3` or `py -3` in place of `python` if needed. No install or upload is required.
