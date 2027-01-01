"""A simple expense tracker for the terminal."""
import database

# Name Input
while True:
    name = input("Geben sie bitte Ihren Namen ein: ")
    # Makes the first letter uppercase, the rest lowercase
    name = name.capitalize()
    # Checks if the name has only letters
    if name.isalpha():
        # if yes, then leave the while-loop
        break
    print("Geben sie bitte einen gültigen Namen ein!")

# Check if the person is in the database
person_id = database.get_person_id(name)

# New Person: ask for the balance and save it in the database
if person_id is None:
    while True:
        try:
            balance = float(input("Geben Sie Ihren Kontostand ein: "))
        except ValueError:
            print("Geben sie bitte einen gültigen Kontostand an!")
            continue

        # The balance must not be negative
        if balance < 0:
            print("Der Kontostand darf nicht kleiner als 0 sein!")
            continue

        # Add the person and the balance to the database
        database.add_person(name, balance)
        # Get the new ID form the database
        person_id = database.get_person_id(name)
        break
        
# Menu
while True:      
    print("1.Ausgabe hinzufügen, 2.Ausgaben anzeigen, 3.Beenden")
    try:
        choice = int(input("Geben sie ihre Auswahl bitte ein: "))
    except ValueError:
        print("Geben Sie bitte eine gültige Programm-Auswahl ein!")
        continue

    # Description + Expense
    if choice == 1:
        while True:
            description = input("Geben sie die Bezeichnung für Ihre Ausgabe ein: ")
            # The description needs min. 3 letters
            letters = 0
            for char in description:
                # Check if it is a letter
                if char.isalpha():
                    letters = letters + 1
            if letters > 2:
                break
            print("Geben Sie bitte eine gültige Bezeichnung an!")

        # Ask for the amount until it is valid
        while True:
            try:
                amount = float(input("Geben sie den Betrag ein: "))
            except ValueError:
                print("Geben Sie bitte einen gültigen Wert ein!")
                continue

            # Amount needs to be positive
            if amount <= 0:
                print("Der Betrag der Ausgabe muss größer als 0 sein!")
                continue

            # Save the expense in the database
            database.add_expenses(person_id, description, amount)
            break 

    # Show Expenses
    elif choice == 2:  
        database.show_expenses(person_id)

    # End
    elif choice == 3:
        break

    else:
        print("Geben Sie bitte eine gültige Eingabe ein: 1, 2 oder 3!")