print("----- Event Reservation System -----")
reservations = []
max_capacity = 10
waiting_list = []

print()
print("Below are the actions that you can take.")
print("1 - Make reservation")
print("2 - Cancel reservation")
print("3 - Search reservation")
print("4 - Show all reservations")
print("5 - Show available seats")
print("6 - Exit")
print()

input = 0

while input != 6:
    input = int(input("Choose what you want to do: "))

    if input == 1:
        name = input("Give your name for the reservation: ")

        if name in reservations:
            print(f"There already is a reservation in the name of {name}")
            continue

        if len(reservations) > 10:
            print("All the reservations are booked, no free reservation.")
            waiting_list.append(name)
            print("You've been put in the waiting list.")
            continue

        reservations.append(name)
        print(f"Reservation made for {name}")
    elif input == 2:
        name = input("Give your name to cancle the reservation: ")

        if name not in reservations:
            print(f"There is no reservation in the name of {name}")
            continue

        reservations.remove(name)
        print(f"The reservation of {name} was cancelled")

        if len(waiting_list) > 0:
            moved_person = waiting_list.pop(0)
            reservations.append(moved_person)
            print(
                f"{moved_person} was moved from the waiting list to the reservations."
            )
    elif input == 3:
        name = input("Give your name to find it in the reservation list: ")

        if name not in reservations:
            print(f"There is no reservation in the name of {name}")
            continue

        print(
            f"Found the reservation of {name} at position {reservations.index(name) + 1}"
        )
    elif input == 4:
        print("Those are the current reservations: ")
        for i in reservations:
            print(f"{i + 1} reserved at position {reservations.index(i)}")
    elif input == 5:
        print(f"Available seats {max_capacity - len(reservations)}")
        reservation_percentage = len(reservations) / max_capacity * 100
        print(f"{reservation_percentage}% is reserved.")
    elif input == 6:
        print("Leaving the reservation app.")
        break
    else:
        print("Invalid input. Please choose 1-6.")
