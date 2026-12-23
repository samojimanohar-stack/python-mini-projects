password = input("Create a password: ")

has_number = False
has_upper = False

for char in password:
    if char.isdigit():
        has_number = True
    if char.isupper():
        has_upper = True

if len(password) >= 8 and has_number and has_upper:
    print("Strong password!")
else:
    print("Weak password! Needs 8+ letters, a number, and a capital letter.")
  
