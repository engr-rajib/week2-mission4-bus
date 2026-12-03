"""This module is used to book a bus ticket, collect ticket fare and keep collection details"""
total_seats = 40
seat_fare = 800
cash_collected = 0.00
seat_sold = 0

while True:
    print("1. Book a Ticket")
    print("2. Check remaining Seats")
    print("3. Today's collection")
    print("4. Close Counter")
    option = int(input("Enter your option (1-4): "))
    if option == 1:
        general_fare = 0.00
        student_fare = 0.00
        child_fare = 0.00
        student_discount = 0.80
        child_discount = 0.50
        flag1 = 0
        while flag1 == 0:
            req_seat = int(input("Enter required no. of seat(s): "))
            if req_seat > total_seats:
                print(f"Sorry, only {total_seats} seat(s) remain.")
                flag1 = 0
            else:
                print("Enter Pasenger's Category")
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
                    flag1 = 1
                else:
                    print("Enter pasenger's category correctly")
                    flag1 = 0
    elif option == 2:
        print("Check remaining seats")
    elif option == 3:
        print("Today's Collection")
    elif option == 4:
        break
    else:
        print("Enter correct option.")
