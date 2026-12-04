"""This module is used to book a bus ticket, collect ticket fare and keep collection details"""
total_seats = 40
seat_fare = 800
total_fare = 0.00
cash_collected = 0.00
general_passenger = 0
student_passenger = 0
child_passenger = 0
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
            req_seat = input("Enter required no. of seat(s): ")
            if req_seat.isdigit():
                req_seat = int(req_seat)
                if req_seat > total_seats:
                    print(f"Sorry, only {total_seats} seat(s) remain.")
                    flag1 = 0
                else:
                    print("Enter Passenger's Category")
                    general_seat = int(input("General: "))
                    student_seat = int(input("Student: "))
                    child_seat = int(input("Child: "))
                    if req_seat == (general_seat + student_seat + child_seat):
                        general_fare = general_seat * seat_fare
                        student_fare = student_seat * seat_fare * student_discount
                        child_fare = child_seat * seat_fare * child_discount
                        total_fare = general_fare + student_fare + child_fare
                        if req_seat >= 5:
                            special_discount = 100.00
                        else:
                            special_discount = 0.00
                        grand_fare = total_fare - special_discount
                        
                        print()
                        print("---------------------------------------")
                        print("     :: Bus Ticket ::")
                        print("---------------------------------------")
                        print("| Category | No. of Seat | Unit Rate | Ticket Price |")
                        print("----------------------------------------------------------------")
                        print(f"|  General  | {general_seat:^5} | {seat_fare:>.2f} | {general_fare: >5,.2f} |")
                        print(f"|  Student  | {student_seat:^5} | {(seat_fare * student_discount):>.2f} | {student_fare: >5,.2f} |")
                        print(f"|  Child    | {child_seat:^5} | {(seat_fare * child_discount):>.2f} | {child_fare: >5,.2f} |")
                        print("----------------------------------------------------------------")
                        print(f"Total fare: {total_fare:>,.2f}")
                        print(f"Special Discount: {special_discount:>.2f}")
                        print("----------------------------------------------------------------")
                        print(f"Total Fare after Special Discount: {grand_fare:>,.2f}")
                        print("----------------------------------------------------------------")
                        print()
                    
                        total_seats -= req_seat
                        seat_sold += req_seat
                        general_passenger += general_seat
                        student_passenger += student_seat
                        child_passenger += child_seat
                        cash_collected += grand_fare
                        flag1 = 1
                    else:
                        print("Enter Passenger's category correctly")
                        flag1 = 0
            else:
                print("Required seat must be numeric value (1 - 40)")
                flag1 = 0
    elif option == 2:
        if total_seats == 0:
            print("All seats are sold. !!! Houseful !!!")
        else:
            print(f"{total_seats} seat(s) remain.")
    elif option == 3:
        print()
        print("---------------------------------------")
        print("Details of Ticket sell and Cash collection.")
        print("---------------------------------------")
        print(f"General Passenger(s): {general_passenger: >5}")
        print(f"Student Passenger(s): {student_passenger: >5}")
        print(f"Child Passenger(s): {child_passenger: >5}")
        print(f"Total Passenger(s): {seat_sold: >5}")
        print(f"Total cash collection: {cash_collected:>,.2f}")
        print("---------------------------------------")
        print()
    elif option == 4:
        break
    else:
        print("Enter correct option.")
