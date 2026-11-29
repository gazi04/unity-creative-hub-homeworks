correct_username = "admin"
correct_password = "python123"

max_attempts = 3
attempts = 0
logged_in = False

print("-----This is your login system-----")
while not logged_in and attempts < max_attempts:
    username = input("Give your username: ")
    password = input("Give your password: ")
    attempts += 1

    if username == correct_username and password == correct_password:
        print("Login succesful")
        logged_in = True
    else:
        print("Invalid credentials")
        attempts_left = max_attempts - attempts
        if attempts_left > 0:
            print(f"Attempts left: {attempts_left}")

if not logged_in:
    print("Account blocked")

print(f"You made {attempts} attempts")
