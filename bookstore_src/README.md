# Assignment 6 - Bookstore Part 1: SQLite Database + Python CLI

**Name:** Saket Bansal

## Description

A music bookstore that sells biographies of musicians, learn-to-play books, music theory books, and printed scores and collections. The data lives in a SQLite database with two tables, 'category' and 'book'. A Python CLI program lets you interact with it.

## Files

- `createTables.sql` - creates the tables
- `insertRows.sql` - inserts 4 categories and books
- `bookstore_cli.py` - Python CRUD program
- `bookstore.db` - database file you will create by running the commands below

## Create the database

Run these commands in the terminal:

```bash
python3 - <<'PY'
import sqlite3
sqlite3.connect('bookstore.db').close()
PY
```

Then load the SQL files using SQLite in Python or DB Browser for SQLite.

If your environment has the `sqlite3` shell installed, you can run:

```bash
sqlite3 bookstore.db < createTables.sql
sqlite3 bookstore.db < insertRows.sql
```

## Run the Python CLI

```bash
python3 bookstore_cli.py
```

## Addtional feature

Menu option 8, **Count books per category**, uses a 'LEFT JOIN' with 'GROUP BY' to show how many books are in each category (categories with no books show 0).

## Notes

- All queries that use user input are parameterized.
- Foreign keys are enabled in both SQL files and the Python connection.
- The `image` field stores the filename only.
- The actual images can be reused later in the Flask web app.
