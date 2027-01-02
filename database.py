import sqlite3

# Connect the database
conn = sqlite3.connect("database.db")
cursor = conn.cursor()


def init_db():
    """Create the tables if they do not exist."""
    # Read the SQL commands from the file
    with open("database.sql") as file:
        sql = file.read()
    # Run the SQL commands
    cursor.executescript(sql)
    conn.commit()

# Create the tables at the start
init_db()


def add_person(name, balance):
    """Add a person and the balance of the person."""
    cursor.execute("INSERT INTO Persons (Name, Balance) VALUES (?, ?)", (name, balance))
    conn.commit()


def get_person_id(name):
    """Return the ID of the person with this name.
    Return None if the person does not exist."""
    cursor.execute("SELECT ID FROM Persons WHERE Name = ?", (name, ))
    person = cursor.fetchall()
    # No person found 
    if person == []:
        return None
    # Return only the ID
    return person[0][0]


def add_expenses(person_id, description, amount):
    """Add an expense for a person."""
    cursor.execute("INSERT INTO Expenses (PersonID, Description, Amount) VALUES (?, ?, ?)", (person_id, description, amount))
    conn.commit()


def show_expenses(person_id):
    """Print the balance, all expenses and the remaining money."""
    # Get the Name and balance 
    cursor.execute("SELECT Name, Balance FROM Persons WHERE ID = ?", (person_id, ))
    person = cursor.fetchall()

    # Get the amount and description from Expenses 
    cursor.execute("SELECT Amount, Description FROM Expenses WHERE PersonID = ?", (person_id, ))
    amount = cursor.fetchall()

    # Print the name and balance
    for row in person:
        print("Name:", row[0], "Kontostand:", row[1])

    # Start with the balance
    rest = person[0][1]
    total = 0

    # No expenses found
    if amount == []:
        print("Sie haben noch keine Ausgaben angegeben!")

    # Prints each expense and add it to the total
    for row in amount:
        print("Betrag:", row[0], "Beschreibung:", row[1])
        total = total + row[0]
    
    # Subtract all expenses from the balance
    rest = rest - total
    print("Restgeld:", round(rest, 2))
    
    # Warn if the account is below zero
    if rest < 0:
        print("ACHTUNG, sie haben ihr Konto überschritten und geraten ins Minus!")
