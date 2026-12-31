import sqlite3

conn = sqlite3.connect("database.db")
cursor = conn.cursor()


def init_db():
    """Create the database at any computer."""
    # Opens the file 'database.sql'
    with open("database.sql") as file:
        # Read the text from the file
        sql = file.read()
    # Run the SQL commands
    cursor.executescript(sql)
    # Save the changes
    conn.commit()

init_db()


def add_person(name, balance):
    """Add a person and the balance of the person."""
    cursor.execute("INSERT INTO Persons (Name, Balance) VALUES (?, ?)", (name, balance))
    conn.commit()


def get_person_id(name):
    """Return the ID of the person with this name."""
    cursor.execute("SELECT ID FROM Persons WHERE Name = ?", (name, ))
    person = cursor.fetchall()
    if person == []:
        return None
    return person[0][0]


def add_expenses(person_id, description, amount):
    """Add the description of the amount to the database."""
    cursor.execute("INSERT INTO Expenses (PersonID, Description, Amount) VALUES (?, ?, ?)", (person_id, description, amount))
    conn.commit()


def show_expenses(person_id):
    """Print all the balances and all expenses of a person."""
    cursor.execute("SELECT Name, Balance FROM Persons WHERE ID = ?", (person_id, ))
    person = cursor.fetchall()

    cursor.execute("SELECT Amount, Description FROM Expenses WHERE PersonID = ?", (person_id, ))
    amount = cursor.fetchall()

    for row in person:
        print("Name:", row[0], "Balance:", row[1],)

    for row in amount:
        print("Amount:", row[0], "Description:", row[1])

