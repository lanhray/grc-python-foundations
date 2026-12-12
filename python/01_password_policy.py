password = "Summer2026!"
print("Checking password:", "*" * len(password))
length_ok = len(password) >= 12
print("Length ok:", length_ok)


has_digit = False
has_upper = False

for char in password:
    if char.isdigit():
        has_digit = True
    if char.isupper():
        has_upper = True
print ("Length (12+):", "PASS" if length_ok else "FAIL")
print ("Digit:", "PASS" if has_digit else "FAIL")
print ("Uppercase:", "PASS" if has_upper else "FAIL")

if length_ok and has_digit and has_upper and not char.isalnum():
    print("Overall:Password is valid.")
else:
    print("Overall: Password is invalid.")