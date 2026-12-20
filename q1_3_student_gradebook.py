# Name: Tanisha Urkude
# Roll No: RU-25-11518
# Unit: 1 - Python Fundamentals, Strings & Tuples
# Question: 1.3 - Immutable Student Gradebook Analytics


def read_int(prompt, low=1):
    while True:
        try:
            v = int(input(prompt))
            if v >= low:
                return v
            print("  Value too small.")
        except ValueError:
            print("  Enter a valid integer.")


def read_mark(prompt):
    while True:
        try:
            v = float(input(prompt))
            if 0 <= v <= 100:
                return v
            print("  Marks must be between 0 and 100.")
        except ValueError:
            print("  Enter a valid number.")


def grade_for(pct):
    if pct >= 80:
        return "A"
    if pct >= 65:
        return "B"
    if pct >= 50:
        return "C"
    if pct >= 40:
        return "D"
    return "F"


n = read_int("Number of students: ")
students = []
for i in range(n):
    print(f"\n--- Student {i + 1} ---")
    roll = read_int("Roll no: ")
    name = input("Name: ").strip()
    marks = tuple(read_mark(f"Marks in subject {j + 1}: ") for j in range(4))
    students.append((roll, name, marks))
students = tuple(students)  # nested tuple of tuples

results = []
for roll, name, (m1, m2, m3, m4) in students:  # tuple unpacking
    total = m1 + m2 + m3 + m4
    pct = total / 4
    passed_all = all(m >= 40 for m in (m1, m2, m3, m4))
    results.append((roll, name, total, pct, grade_for(pct), passed_all))
results = tuple(results)

print("\n" + "=" * 62)
print(f"{'Roll':<6}{'Name':<18}{'Total':>8}{'Percent':>10}{'Grade':>7}{'AllPass':>9}")
print("=" * 62)
for roll, name, total, pct, g, p in results:
    print(f"{roll:<6}{name:<18}{total:>8.1f}{pct:>9.2f}%{g:>7}{'Yes' if p else 'No':>9}")

topper = max(results, key=lambda r: r[3])
lowest = min(results, key=lambda r: r[3])
print(f"\nClass topper  : {topper[1]} ({topper[3]:.2f}%)")
print(f"Lowest scorer : {lowest[1]} ({lowest[3]:.2f}%)")

print("\nSubject-wise averages:")
for j in range(4):
    s = 0
    for st in students:
        s += st[2][j]
    print(f"  Subject {j + 1}: {s / len(students):.2f}")

print("Students passing all subjects:", sum(1 for r in results if r[5]))
ranked = tuple(r[1] for r in sorted(results, key=lambda r: r[3], reverse=True))
print("Ranked by percentage:", ranked)
