import re
from datetime import datetime, timezone
from pathlib import Path
import pandas as pd


def load(path="deadlines.csv") -> pd.DataFrame:
    df = pd.read_csv(path)
    df["due_date"] = pd.to_datetime(df["due_date"])
    today = pd.Timestamp.today().normalize()
    df["days_left"] = (df["due_date"] - today).dt.days
    df["priority"] = df["days_left"].apply(rank)
    return df.sort_values("days_left").reset_index(drop=True)


def rank(days: int) -> str:
    if days < 0:
        return "OVERDUE"
    if days <= 7:
        return "URGENT (7 days)"
    if days <= 30:
        return "SOON (30 days)"
    return "LATER"


def write_digest(df: pd.DataFrame, path="weekly_digest.md"):
    lines = [f"# Weekly Priority Digest ({datetime.now():%d %b %Y})\n"]
    for level in ["OVERDUE", "URGENT (7 days)", "SOON (30 days)", "LATER"]:
        group = df[df["priority"] == level]
        if group.empty:
            continue
        lines.append(f"\n## {level}\n")
        for _, r in group.iterrows():
            lines.append(
                f"- **{r['item']}** ({r['type']}, {r['client']}) | "
                f"owner: {r['owner']} | due {r['due_date']:%d %b %Y} "
                f"({r['days_left']} days)"
            )
    Path(path).write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote {path}")


def write_ics(df: pd.DataFrame, path="deadlines.ics"):
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    out = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//DeadlineTracker//EN"]
    for i, r in df.iterrows():
        d = r["due_date"].strftime("%Y%m%d")
        out += [
            "BEGIN:VEVENT",
            f"UID:{i}-{d}@deadline-tracker",
            f"DTSTAMP:{stamp}",
            f"DTSTART;VALUE=DATE:{d}",
            f"SUMMARY:{r['type']}: {r['item']} ({r['client']})",
            f"DESCRIPTION:Owner: {r['owner']}",
        ]
        for days in (7, 1):
            out += [
                "BEGIN:VALARM",
                "ACTION:DISPLAY",
                f"DESCRIPTION:{r['item']} due in {days} day(s)",
                f"TRIGGER:-P{days}D",
                "END:VALARM",
            ]
        out.append("END:VEVENT")
    out.append("END:VCALENDAR")
    Path(path).write_text("\r\n".join(out), encoding="utf-8")
    print(f"Wrote {path}")


def standard_name(client: str, doc_type: str, date: str, version: int, ext: str) -> str:
    """standard_name('Rai Residence','Design Submission','2026-12-22',2,'pdf')
    -> 2026-12-22_Rai-Residence_Design-Submission_v2.pdf"""
    clean = lambda s: re.sub(r"[^A-Za-z0-9]+", "-", s).strip("-")
    return f"{date}_{clean(client)}_{clean(doc_type)}_v{version}.{ext}"


if __name__ == "__main__":
    data = load()
    write_digest(data)
    write_ics(data)
    print(standard_name("Rai Residence", "Design Submission", "2026-12-22", 2, "pdf"))