\# Deadline \& Renewal Tracker with Weekly Digest



\## Problem

Busy executives and operations teams risk missing contract renewals, permit filings, and design handoffs when deadlines live in static spreadsheets without automated triage or standardized file naming.



\## What It Does

\- \*\*Urgency Triage:\*\* Parses deadline CSVs and categorizes tasks into `OVERDUE`, `URGENT (7 days)`, `SOON (30 days)`, and `LATER`.

\- \*\*Executive Weekly Digest:\*\* Generates a clean, leadership-ready Markdown brief (`weekly\_digest.md`) grouped by priority.

\- \*\*Automated Calendar Reminders:\*\* Exports an `.ics` calendar file (`deadlines.ics`) pre-configured with 7-day and 1-day alert notifications.

\- \*\*File Naming Standardization:\*\* Formats project deliverables into a consistent convention (`YYYY-MM-DD\_Client\_DocType\_vN.ext`).



\## How to Run

1\. Install pandas:

&#x20;  ```bash

&#x20;  pip install pandas

