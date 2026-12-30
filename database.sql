-- Table for the persons
CREATE TABLE IF NOT EXISTS Persons(
    ID INTEGER,
    Name TEXT NOT NULL,
    Balance REAL NOT NULL,
    PRIMARY KEY(ID)
);

-- Table for the expenses
CREATE TABLE IF NOT EXISTS Expenses(
    ID INTEGER,
    PersonID INTEGER NOT NULL,
    Description TEXT NOT NULL,
    Amount REAL NOT NULL,
    PRIMARY KEY(ID),
    FOREIGN KEY(PersonID) REFERENCES Persons(ID)
);