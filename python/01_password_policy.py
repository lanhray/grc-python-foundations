# Ex 01: Password policy checker
# Control: password complexity (ISO 27001 A.5.17 Authentication information)

password = "Summer2026!"
print("Checking password:", "*" * len(password))
length_ok = len(password) >= 12
# print("Length ok:", length_ok)


has_digit = False
has_upper = False
has_special = False

for char in password:
    if char.isdigit():
        has_digit = True
    if char.isupper():
        has_upper = True
    if not char.isalnum():
        has_special = True

print ("Length (12+):", "PASS" if length_ok else "FAIL")
print ("Digit:", "PASS" if has_digit else "FAIL")
print ("Uppercase:", "PASS" if has_upper else "FAIL")
print ("Special character:", "PASS" if has_special else "FAIL")

if length_ok and has_digit and has_upper and has_special:
    print("Overall:Password is valid.")
else:
    print("Overall: Password is invalid.")