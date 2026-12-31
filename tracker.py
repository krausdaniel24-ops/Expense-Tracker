import database 

while True:
    name = input("Geben sie bitte Ihren Namen ein: ")
    if name.isalpha():
        break
    print("Geben sie bitte einen gültigen Namen ein!")
    

person_id = database.get_person_id(name)
if person_id is None:
    balance = float(input("Geben Sie Ihren Kontostand ein: "))
    database.add_person(name, balance)
    person_id = database.get_person_id(name)

while True:      
    print("1.Ausgaben-Bezeichnung angeben, 2.Ausgabe angeben, 3.Beenden")
    try:
        choice = int(input("Geben sie ihre Auswahl bitte ein: "))
    except ValueError:
        print("Geben Sie bitte eine gültige Programm-Auswahl ein!")

    if choice == 1:
        description = input("Geben sie die Bezeichnung für Ihre Ausgabe ein: ")

    elif choice == 2:  
        try:
            amount = float(input("Geben sie den Betrag ein: "))
        except ValueError:
            print("Geben Sie bitte einen gültigen Wert ein: ")
            continue
        database.add_expenses(person_id, description, amount)
    else:
        break
