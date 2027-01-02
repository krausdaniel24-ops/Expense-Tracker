# Expense-Tracker

A simple expense tracker for the terminal, written in Python with SQLite.
You can save your expenses and see how much money you have left.
The program is in German.

## Features
- Creates a new person with a name and a balance
- Saves expenses with a description and an amount
- Shows all your expenses and the remaining money
- Warns you if your account is below zero
- Catches wrong inputs and asks again

## How to run
```bash
git clone https://github.com/krausdaniel24-ops/Expense-Tracker.git
cd Expense-Tracker
python tracker.py
```

## Files
- `tracker.py`: the menu and all inputs
- `database.py`: saves and loads the data
- `database.sql`: creates the tables

## Example
```
Geben sie bitte Ihren Namen ein: Daniel
Geben Sie Ihren Kontostand ein: 500
1.Ausgabe hinzufügen, 2.Ausgaben anzeigen, 3.Beenden
Geben sie ihre Auswahl bitte ein: 1
Geben sie die Bezeichnung für Ihre Ausgabe ein: Döner
Geben sie den Betrag ein: 7.50
1.Ausgabe hinzufügen, 2.Ausgaben anzeigen, 3.Beenden
Geben sie ihre Auswahl bitte ein: 2
Name: Daniel Kontostand: 500.0
Betrag: 7.5 Beschreibung: Döner
Restgeld: 492.5
```