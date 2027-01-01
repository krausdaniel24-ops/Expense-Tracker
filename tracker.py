import database

while True:
    name = input("Geben sie bitte Ihren Namen ein: ")
    name = name.capitalize()
    if name.isalpha():
        break
    print("Geben sie bitte einen gültigen Namen ein!")

    

person_id = database.get_person_id(name)
if person_id is None:
    while True:
        try:
            balance = float(input("Geben Sie Ihren Kontostand ein: "))
        except ValueError:
            print("Geben sie bitte einen gültigen Kontostand an!")
            continue
        database.add_person(name, balance)
        person_id = database.get_person_id(name)
        break
        

while True:      
    print("1.Ausgaben hinzufügen, 2.Ausgabe anzeigen, 3.Beenden")
    try:
        choice = int(input("Geben sie ihre Auswahl bitte ein: "))
    except ValueError:
        print("Geben Sie bitte eine gültige Programm-Auswahl ein!")
        continue

    # Description + Expense
    if choice == 1:
        description = input("Geben sie die Bezeichnung für Ihre Ausgabe ein: ")
        try:
            amount = float(input("Geben sie den Betrag ein: "))
        except ValueError:
            print("Geben Sie bitte einen gültigen Wert ein: ")
            continue
        database.add_expenses(person_id, description, amount)

    # Show Expenses
    elif choice == 2:  
        database.show_expenses(person_id)

    # End
    elif choice == 3:
        break

    else:
        print("Geben Sie bitte eine gültige Eingabe ein: 1, 2 oder 3!")