# Name: Tanisha Urkude
# Roll No: RU-25-11518
# Unit: 4 - File Handling & Introduction to NumPy
# Question: 4.1 - Multi-File Log Analyzer & Report Generator
import datetime
import os
import random
import re
from collections import Counter

os.chdir(os.path.dirname(os.path.abspath(__file__)))
random.seed(7)

messages = {
    "INFO": ["User login successful", "Request processed", "Cache refreshed", "Service started"],
    "WARNING": ["Disk usage high", "Slow response detected", "Retry attempt for request"],
    "ERROR": ["Database connection failed", "Request timeout", "Null pointer in handler"],
}

# 1) Generate server.log (write mode)
with open("server.log", "w") as f:
    t = datetime.datetime(2026, 12, 20, 9, 0, 0)
    for _ in range(24):
        level = random.choices(["INFO", "WARNING", "ERROR"], weights=[5, 3, 2])[0]
        f.write(f"{t:%Y-%m-%d %H:%M:%S} {level} {random.choice(messages[level])}\n")
        t += datetime.timedelta(minutes=random.randint(1, 9))

# 2) Parse (read mode)
lines = words = chars = 0
levels = Counter()
word_counter = Counter()
with open("server.log", "r") as f:
    for line in f:
        lines += 1
        words += len(line.split())
        chars += len(line)
        m = re.match(r"\S+ \S+ (INFO|WARNING|ERROR) (.*)", line)
        if m:
            levels[m.group(1)] += 1
            word_counter.update(w.lower() for w in re.findall(r"[A-Za-z]+", m.group(2)))

top5 = word_counter.most_common(5)

# 3) Write report (write mode)
with open("report.txt", "w") as r:
    r.write("SERVER LOG REPORT\n" + "=" * 30 + "\n")
    r.write(f"Total lines      : {lines}\n")
    r.write(f"Total words      : {words}\n")
    r.write(f"Total characters : {chars}\n\nSeverity counts:\n")
    for lvl in ("INFO", "WARNING", "ERROR"):
        r.write(f"  {lvl:<8}: {levels[lvl]}\n")
    r.write("\nTop 5 frequent words (in messages):\n")
    for w, c in top5:
        r.write(f"  {w:<12}: {c}\n")

# 4) Append audit entry (append mode)
with open("audit.txt", "a") as a:
    a.write(f"Report generated at {datetime.datetime.now():%Y-%m-%d %H:%M:%S}\n")

with open("report.txt") as r:
    print(r.read())
print("Files written: server.log, report.txt, audit.txt")
