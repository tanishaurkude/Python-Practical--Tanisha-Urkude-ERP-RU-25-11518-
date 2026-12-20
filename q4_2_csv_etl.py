# Name: Tanisha Urkude
# Roll No: RU-25-11518
# Unit: 4 - File Handling & Introduction to NumPy
# Question: 4.2 - Structured Data ETL Pipeline (CSV -> JSON & XML & HTML)
import csv
import json
import os
import xml.etree.ElementTree as ET

os.chdir(os.path.dirname(os.path.abspath(__file__)))

rows = [
    (1, "Aarav Sharma", "CSE", 82, "Pass"),
    (2, "Diya Patel", "ECE", 74, "Pass"),
    (3, "Kabir Khan", "CSE", 38, "Fail"),
    (4, "Meera Nair", "MECH", 91, "Pass"),
    (5, "Rohan Das", "ECE", 56, "Pass"),
    (6, "Isha Gupta", "CIVIL", 67, "Pass"),
    (7, "Arjun Reddy", "MECH", 45, "Pass"),
    (8, "Sana Qureshi", "CSE", 88, "Pass"),
    (9, "Vikram Joshi", "CIVIL", 33, "Fail"),
    (10, "Tanvi Kulkarni", "ECE", 79, "Pass"),
    (11, "Yash Mishra", "CSE", 62, "Pass"),
    (12, "Pooja Iyer", "MECH", 58, "Pass"),
]
with open("students.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["ID", "Name", "Branch", "Score", "Status"])
    w.writerows(rows)

with open("students.csv", newline="") as f:
    records = list(csv.DictReader(f))
for r in records:
    r["ID"] = int(r["ID"])
    r["Score"] = int(r["Score"])

scores = [r["Score"] for r in records]
print(f"Records: {len(records)} | Mean: {sum(scores) / len(scores):.2f} | "
      f"Min: {min(scores)} | Max: {max(scores)}")
groups = {}
for r in records:
    groups.setdefault(r["Branch"], []).append(r["Score"])
print("Per-branch stats:")
for b, s in groups.items():
    print(f"  {b:<6} count={len(s)} mean={sum(s) / len(s):.2f} min={min(s)} max={max(s)}")

THRESHOLD = 50
filtered = [r for r in records if r["Score"] >= THRESHOLD]
print(f"Records with Score >= {THRESHOLD}: {len(filtered)}")

# JSON
summary = {"count": len(records), "mean": round(sum(scores) / len(scores), 2),
           "min": min(scores), "max": max(scores),
           "per_branch": {b: {"count": len(s), "mean": round(sum(s) / len(s), 2)}
                          for b, s in groups.items()}}
with open("students.json", "w") as f:
    json.dump({"summary": summary, "filtered_records": filtered}, f, indent=4)

# XML
root = ET.Element("students", threshold=str(THRESHOLD))
for r in filtered:
    st = ET.SubElement(root, "student", id=str(r["ID"]))
    for k in ("Name", "Branch", "Score", "Status"):
        ET.SubElement(st, k.lower()).text = str(r[k])
ET.indent(root)
ET.ElementTree(root).write("students.xml", encoding="utf-8", xml_declaration=True)

# HTML
html = ["<html><head><title>Student Report</title><style>",
        "body{font-family:Arial;margin:30px}table{border-collapse:collapse;width:70%}",
        "th{background:#4a3fa3;color:#fff}th,td{border:1px solid #ccc;padding:8px;text-align:left}",
        "tr:nth-child(even){background:#f3f1ff}</style></head><body>",
        f"<h2>Student Report (Score &ge; {THRESHOLD})</h2><table>",
        "<tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>"]
for r in filtered:
    html.append(f"<tr><td>{r['ID']}</td><td>{r['Name']}</td><td>{r['Branch']}</td>"
                f"<td>{r['Score']}</td><td>{r['Status']}</td></tr>")
html.append(f"</table><p>Mean score (all): {summary['mean']} | "
            f"Min: {summary['min']} | Max: {summary['max']}</p></body></html>")
with open("students.html", "w") as f:
    f.write("\n".join(html))
print("Exported: students.json, students.xml, students.html")
