"""This module is used to book a bus ticket, collect ticket fare and keep collection details"""
total_seats = 40
seat_fare = 800
total_fare = 0.00
cash_collected = 0.00
seat_sold = 0

while True:
    print()
    print("Book Bus Ticket for Dhaka to Chattogram Route")
    print("-----------------------------------------------")
    print("1. Book a Ticket")
    print("2. Check remaining Seats")
    print("3. Today's collection")
    print("4. Close Counter")
    option = int(input("Enter your option (1-4): "))
    print()
    if option == 1:
        general_fare = 0.00
        student_fare = 0.00
        child_fare = 0.00
        student_discount = 0.80
        child_discount = 0.50
        special_discount = 100.00
        flag1 = 0
        while flag1 == 0:
            req_seat = int(input("Enter required no. of seat(s): "))
            if req_seat > total_seats:
                print(f"Sorry, only {total_seats} seat(s) remain.")
                flag1 = 0
            else:
                print("Enter Passenger's Category")
                general_seat = int(input("General: "))
                student_seat = int(input("Student: "))
                child_seat = int(input("Child: "))
                if req_seat == (general_seat + student_seat + child_seat):
                    print(
                        f"You choose {general_seat} General, {student_seat} Student and {child_seat} Child Seat(s)")
                    general_fare = general_seat * seat_fare
                    student_fare = student_seat * seat_fare * student_discount
                    child_fare = child_seat * seat_fare * child_discount

                    print(
                        f"General Passenger => {general_seat} x {seat_fare} = {general_fare:.2f}")
                    print(
                        f"Student Passenger => {student_seat} x {seat_fare} x {student_discount} = {student_fare:.2f}")
                    print(
                        f"Child Passenger => {child_seat} x {seat_fare} x {child_discount} = {child_fare:.2f}")
                    total_seats = total_seats - req_seat
                    seat_sold = seat_sold + req_seat
                    cash_collected = cash_collected + \
                        (general_fare + student_fare + child_fare)
                    flag1 = 1
                else:
                    print("Enter pasenger's category correctly")
                    flag1 = 0
    elif option == 2:
        print(f"{total_seats} seat(s) remain.")
    elif option == 3:
        print(f"Ticket sold: {seat_sold}")
        print(f"Cash collected: {cash_collected:.2f}")
    elif option == 4:
        break
    else:
        print("Enter correct option.")
