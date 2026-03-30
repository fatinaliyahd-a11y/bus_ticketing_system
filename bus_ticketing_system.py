import random
import os  

# Sample bus options (Bus No, Name, Time, Price, Total Seats)
BUS_LIST = [
    ("B101", "Transnational", "08:00 AM", 15.00, 7),
    ("B202", "Plusliner", "10:30 AM", 18.50, 7),
    ("B303", "Etika Express", "01:00 PM", 20.00, 7),
    ("B404", "Mayang Sari", "03:45 PM", 22.75, 7),
    ("B505", "Konsortium", "06:00 PM", 25.00, 7)
]

# Generate a unique booking ID
def generate_booking_id():
    return "B" + str(random.randint(1000, 9999))

# Validate date format (YYYY-MM-DD)
def is_valid_date(date):
    parts = date.split("-")
    return len(parts) == 3 and all(part.isdigit() for part in parts) and 1 <= int(parts[1]) <= 12 and 1 <= int(parts[2]) <= 31

# Function to check total tickets sold for a specific date
def count_bookings_for_date(date):
    total_tickets_sold = 0  
    try:
        with open("bookings.txt", "r") as file:
            for line in file:
                data = line.strip().split(",")
                if len(data) > 9 and data[4] == date:
                    total_tickets_sold += int(data[9])
    except FileNotFoundError:
        total_tickets_sold = 0  

    return total_tickets_sold

# Function to save booking details
def save_booking(name, from_location, to_location, date, bus_no, bus_name, time, price, tickets, booking_id):
    file_path = "bookings.txt"

    if not os.path.exists(file_path):
        with open(file_path, "w") as file:
            file.write("BookingID,Name,From,To,Date,BusNo,BusName,Time,Price,Tickets\n")

    with open(file_path, "a") as file:
        file.write(f"{booking_id},{name},{from_location},{to_location},{date},{bus_no},{bus_name},{time},{price},{tickets}\n")

    os.system(f'notepad.exe {file_path}')

    print("\n == Booking Successful! ==\n")
    print(" Here is your ticket:")
    print("============================")
    print(f"Booking ID: {booking_id}")
    print(f"Passenger: {name.upper()}")
    print(f"From: {from_location.upper()}")
    print(f"To: {to_location.upper()}")
    print(f"Date: {date}")
    print(f"Bus No: {bus_no}")
    print(f"Bus Name: {bus_name}")
    print(f"Time: {time}")
    print(f"Price per ticket: RM {price:.2f}")
    print(f"Total tickets booked: {tickets}")
    print(f"Total Amount: RM {tickets * price:.2f}")
    print("============================")
# Function to book a ticket
def book_ticket(customer_name):
    from_location = input("Enter departure location: ").strip().title()
    to_location = input("Enter destination: ").strip().title()

    # Validate date entry
    date = input("Enter travel date (YYYY-MM-DD): ").strip()
    while not is_valid_date(date):
        print(" Invalid date format! Please use YYYY-MM-DD.")
        date = input("Enter travel date again: ").strip()

    total_tickets_sold = count_bookings_for_date(date)
    max_tickets = len(BUS_LIST) * 7  
    tickets_left = max_tickets - total_tickets_sold

    if tickets_left <= 0:
        print(f"\n No tickets available for {date}. Please choose another date.")
        return book_ticket(customer_name)  

    print("\n Available Buses:")
    print("Bus No | Bus Name       | Departure Time | Price (RM)")
    for bus in BUS_LIST:
        print(f"{bus[0]}   | {bus[1]:<15} | {bus[2]}       | {bus[3]:.2f}")

    # Validate bus choice
    bus_choice = input("\nEnter Bus No to book: ").strip().upper()
    selected_bus = next((bus for bus in BUS_LIST if bus[0] == bus_choice), None)

    while not selected_bus:
        print(" Invalid Bus No! Please select a valid Bus No.")
        bus_choice = input("\nEnter Bus No again: ").strip().upper()
        selected_bus = next((bus for bus in BUS_LIST if bus[0] == bus_choice), None)

    # Validate ticket amount
    while True:
        try:
            tickets = int(input(f"How many tickets do you want to book? (Available: {tickets_left}): "))
            if 0 < tickets <= tickets_left:
                break
            else:
                print(" Invalid ticket amount. Please enter a valid number.")
        except ValueError:
            print(" Please enter a numeric value.")

    booking_id = generate_booking_id()
    save_booking(customer_name, from_location, to_location, date, selected_bus[0], selected_bus[1], selected_bus[2], selected_bus[3], tickets, booking_id)

# Function to count bookings for a specific date and calculate total price
def count_bookings():
    date = input("Enter date to count bookings (YYYY-MM-DD): ").strip()
    while not is_valid_date(date):
        print(" Invalid date format! Please use YYYY-MM-DD.")
        date = input("Enter date again: ").strip()

    total_tickets_sold = 0
    total_price = 0.0

    try:
        with open("bookings.txt", "r") as file:
            for line in file:
                data = line.strip().split(",")
                if len(data) > 9 and data[4] == date:
                    tickets = int(data[9])  # Number of tickets booked
                    price_per_ticket = float(data[8])  # Ticket price
                    total_tickets_sold += tickets
                    total_price += tickets * price_per_ticket
    except FileNotFoundError:
        total_tickets_sold = 0
        total_price = 0.0

    max_tickets = len(BUS_LIST) * 7  # Maximum tickets available (7 per bus)
    tickets_left = max_tickets - total_tickets_sold

    print(f"\n Total tickets sold on {date}: {total_tickets_sold}")
    print(f" Tickets remaining: {tickets_left}")
    print(f" Total price collected: RM {total_price:.2f}")  # Display total price


# Function to search for a booking
def search_booking():
    booking_id = input("Enter Booking ID to search: ").strip().upper()

    try:
        with open("bookings.txt", "r") as file:
            for line in file:
                data = line.strip().split(",")
                if data[0] == booking_id:
                    print("\n== BOOKING DETAILS ==")
                    print("============================")
                    print(f"Booking ID: {data[0]}")
                    print(f"Customer Name: {data[1].upper()}")
                    print(f"From: {data[2].upper()}")
                    print(f"To: {data[3].upper()}")
                    print(f"Date: {data[4]}")
                    print(f"Bus No: {data[5]}")
                    print(f"Bus Name: {data[6]}")
                    print(f"Time: {data[7]}")
                    print(f"Price per ticket: RM {data[8]}")
                    print(f"Tickets booked: {data[9]}")
                    print("============================")
                    return
        print(" Booking ID not found!")
    except FileNotFoundError:
        print(" No bookings found!")

# Function to display menu
def menu(customer_name):
    print("\n == BUS TICKETING SYSTEM ==")
    print("1. Book a Ticket")
    print("2. Search Booking")
    print("3. Count Bookings")
    print("4. Exit")

    choice = input("Select an option: ").strip()
    
    if choice == "1":
        book_ticket(customer_name)
        menu(customer_name)
    elif choice == "2":
        search_booking()
        menu(customer_name)
    elif choice == "3":
        count_bookings()
        menu(customer_name)
    elif choice == "4":
        print("\nThank you for using the Bus Ticketing System!\n")

# Run the program
print("\n== WELCOME TO BUS TICKETING SYSTEM ==")
name = input("\nEnter your full name (min 5 characters): ").strip().title()
while len(name) < 5 or not name.replace(" ", "").isalpha():
    print(" Invalid name! Must be at least 5 characters long.")
    name = input("Enter name again: ").strip().title()

menu(name)
