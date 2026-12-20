# Name: Tanisha Urkude
# Roll No: RU-25-11518
# Unit: 1 - Python Fundamentals, Strings & Tuples
# Question: 1.2 - Text Forensics & Password Policy Auditor
import re
import string


def mask_email(email):
    user, domain = email.split("@", 1)
    return user[:1] + "*" * (len(user) - 1) + "@" + domain


def mask_phone(phone):
    return "*" * (len(phone) - 4) + phone[-4:]


def password_report(pwd):
    rules = [
        ("Length >= 10", len(pwd) >= 10),
        ("Upper and lower case", any(c.isupper() for c in pwd) and any(c.islower() for c in pwd)),
        ("Contains a digit", any(c.isdigit() for c in pwd)),
        ("Contains a symbol", any(not c.isalnum() and not c.isspace() for c in pwd)),
        ("No spaces", " " not in pwd),
    ]
    score = 0
    for name, ok in rules:
        print(f"  [{'PASS' if ok else 'FAIL'}] {name}")
        if ok:
            score += 1
    labels = {5: "Very Strong", 4: "Strong", 3: "Medium", 2: "Weak", 1: "Very Weak", 0: "Very Weak"}
    print(f"  Strength score: {score}/5 ({labels[score]})")


text = input("Enter a multi-word paragraph: ")
pwd = input("Enter a candidate password: ")

print("\n===== TEXT REPORT =====")
words = [w.strip(string.punctuation) for w in text.split()]
words = [w for w in words if w]
sentences = [s for s in re.split(r"[.!?]+", text) if s.strip()]
print("Word count     :", len(words))
print("Sentence count :", len(sentences))

upper = lower = digits = spaces = special = 0
for ch in text:
    if ch.isupper():
        upper += 1
    elif ch.islower():
        lower += 1
    elif ch.isdigit():
        digits += 1
    elif ch.isspace():
        spaces += 1
    else:
        special += 1
print(f"Characters -> Upper: {upper}, Lower: {lower}, Digits: {digits}, "
      f"Special: {special}, Spaces: {spaces}")

palins = sorted({w for w in words if len(w) > 1 and w.lower() == w.lower()[::-1]})
print("Palindrome words :", palins if palins else "None")
print("Reversed words   :", " ".join(w[::-1] for w in words))
print("Reversed text    :", text[::-1])
print("First 20 chars   :", text[:20])

masked = re.sub(r"[\w.+-]+@[\w-]+\.[\w.]+", lambda m: mask_email(m.group()), text)
masked = re.sub(r"\b\d{10}\b", lambda m: mask_phone(m.group()), masked)
print("Masked preview   :", masked)

print("\n===== PASSWORD AUDIT =====")
password_report(pwd)
