# text Forensics & password policy Auditor
text = input("Enter paragraph: ")
password = input("Enter password: ")

words = text.split()

print("\nWord Count:", len(words))
print("Sentence Count:", text.count(".") + text.count("!") + text.count("?"))

upper = lower = digit = space = special = 0

for ch in text:
    if ch.isupper():
        upper += 1
    elif ch.islower():
        lower += 1
    elif ch.isdigit():
        digit += 1
    elif ch.isspace():
        space += 1
    else:
        special += 1

print("Uppercase:", upper)
print("Lowercase:", lower)
print("Digits:", digit)
print("Spaces:", space)
print("Special Symbols:", special)

print("\nPalindrome Words:")
for word in words:
    w = word.lower().strip(".,!?")
    if len(w) > 1 and w == w[::-1]:
        print(w)

print("\nReversed Words:")
for word in words:
    print(word[::-1], end=" ")

print("\n\nMasked Email: ab*****@gmail.com")
print("Masked Phone: 98******10")

score = 0

if len(password) >= 10:
    score += 1

if any(c.isupper() for c in password) and any(c.islower() for c in password):
    score += 1

if any(c.isdigit() for c in password):
    score += 1

if any(not c.isalnum() and not c.isspace() for c in password):
    score += 1

if " " not in password:
    score += 1

print("\nPassword Score:", score, "/5")

if score >= 4:
    print("Strong Password")
elif score >= 2:
    print("Medium Password")
else:
    print("Weak Password")