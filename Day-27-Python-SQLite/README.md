# Day 27: Python SQLite Database (sqlite3)

## Overview

SQLite is a file-based relational database built into Python. This day covers creating tables, running CRUD queries safely, enforcing data rules with constraints, using transactions, joining tables, and testing database code.

## Learning Objectives

- Connect to SQLite and run SQL from Python
- Perform INSERT, SELECT, UPDATE and DELETE
- Prevent SQL injection with parameterized queries
- Use transactions with `commit`, `rollback` and `with conn:`
- Enforce data quality with constraints and foreign keys
- Use JOIN, GROUP BY and aggregate functions
- Test database code with in-memory databases

## Concepts Covered

- `sqlite3.connect`, cursor, `execute`, `executemany`, `executescript`
- `fetchone`, `fetchall`, `sqlite3.Row`
- Placeholders (`?`) and SQL injection
- `PRIMARY KEY`, `NOT NULL`, `UNIQUE`, `CHECK`, `FOREIGN KEY`
- `sqlite3.IntegrityError`
- `:memory:` databases

## File map

| Folder | What to run | Where the data lives |
| --- | --- | --- |
| [Programs](#programs) | Six numbered demos | Programs 01–03 share `school.db`. Each later demo runs in memory. |
| [Practice](#practice-exercises) | Four scripts and a repository with tests | The exercises and repository tests run in memory. |
| [Mini project](#student-record-manager-v3) | Start `main.py` | The app saves `students.db`. Tests use temporary files. |

```mermaid
flowchart TD
    A["Day 27"] --> B["programs"]
    B --> C["01 creates school.db"]
    C --> D["02 reads it"]
    D --> E["03 changes it"]
    B --> F["04 to 06 run independently"]
    A --> G["practice"]
    G --> H["01 to 04 run independently"]
    G --> I["test_students_repo.py"]
    I --> J["students_repo.py"]
    A --> K["mini_project"]
    K --> L["main.py"]
    K --> M["test_db.py"]
    L --> N["db.py"]
    M --> N
    L --> O["db.log"]
    N --> P["SQLite and JSON files"]
```

## How to run

Start in `Day-27-Python-SQLite` with Python 3.10 or newer. Python includes `sqlite3`. The [requirements file](requirements.txt) lists the packages for testing.

```powershell
python -m pip install -r requirements.txt
python -m pytest -q practice/test_students_repo.py mini_project/test_db.py
```

Run the first three demos in order from the same folder. **Program 01 resets the students table in school.db.**

```powershell
cd programs
python 01_create_insert.py
python 02_select_fetch.py
python 03_update_delete.py
cd ..
```

Try a standalone exercise and launch the manager. The app resolves database, log and JSON paths from the current working directory.

```powershell
python practice/03_bank_transfer.py
cd mini_project
python main.py
```

Choose **1** to add a student, **2** to list records and **0** to exit. Restart the app and choose **2** again to check persistence. Option **9** reads `students.json` by default, or you can enter another path.

## Programs

### [01_create_insert.py](programs/01_create_insert.py) — Create and seed the table

**Running this again drops the existing `students` table in `school.db`.** The batch reports two inserts because Amit was inserted separately.

```mermaid
flowchart TD
    A["Open school.db"] --> B["Drop and recreate students"]
    B --> C["Insert Amit"]
    C --> D["Batch insert Neha and Tejas"]
    D --> E["Commit and print batch count"]
```

### [02_select_fetch.py](programs/02_select_fetch.py) — Read and summarize marks

Immediately after program 01, the summary is **3 students, 85.33 average, 95.5 best**.

```mermaid
flowchart TD
    A["Open school.db"] --> B["Fetch all rows by descending marks"]
    B --> C["Fetch names with marks above 80"]
    C --> D["Fetch one row with COUNT, AVG and MAX"]
    D --> E["Print summary and close"]
```

### [03_update_delete.py](programs/03_update_delete.py) — Change two records together

Both changes belong to one transaction. The script prints the affected row counts, then shows the remaining students on success.

```mermaid
flowchart TD
    A["Enter transaction"] --> B["Set Amit to 80 marks"]
    B --> C["Delete Tejas"]
    B -->|Error| D["Roll back"]
    C -->|Error| D
    C -->|Success| E["Commit and list remaining rows"]
```

### [04_sql_injection.py](programs/04_sql_injection.py) — Compare two login queries

The same sample input produces different results. Binding values with `?` keeps user input separate from the SQL statement.

```mermaid
flowchart TD
    A["Create one in-memory user"] --> B["login_unsafe with formatted SQL"]
    B --> C["Wrong password returns False"]
    B --> D["Demo input returns True"]
    A --> E["login_safe with bound values"]
    E --> F["Demo input returns False"]
```

### [05_row_factory_and_errors.py](programs/05_row_factory_and_errors.py) — Handle rejected rows

Each failed insert has its own transaction. The original row remains available by column name through `sqlite3.Row`.

```mermaid
flowchart TD
    A["Commit one valid student"] --> B["Try duplicate email, invalid marks and missing email in turn"]
    B --> C["Catch each IntegrityError"]
    C --> D["Print named fields and row dictionary"]
    D --> E["Count one saved row"]
```

### [06_foreign_key_join.py](programs/06_foreign_key_join.py) — Group students by department

The join matches `students.dept_id` to `departments.id`. CSE has one student and ECE has three.

```mermaid
flowchart TD
    A["Enable foreign keys"] --> B["Seed two departments and four students"]
    B --> C["Join and group by department"]
    C --> D["Print counts and averages, highest average first"]
    D --> E["Reject unknown department 99"]
```

## Practice exercises

### [01_library_db.py](practice/01_library_db.py) — Calculate inventory value

The five books total **3,848.50**. The price constraint rejects the extra book priced at zero.

```mermaid
flowchart TD
    A["Require positive prices"] --> B["Insert five books"]
    B --> C["Print cheapest first"]
    C --> D["Sum prices"]
    D --> E["Try zero price and catch IntegrityError"]
```

### [02_search_books.py](practice/02_search_books.py) — Search titles and authors

`escape_like` treats wildcard characters literally. Searching for `%` finds only **100% Python**.

```mermaid
flowchart TD
    A["Trim keyword"] --> B{"Empty?"}
    B -->|Yes| C["Return no matches"]
    B -->|No| D["Escape backslash, percent and underscore"]
    D --> E["Bind pattern to both LIKE conditions"]
    E --> F["Return matches sorted by title"]
    C --> G["Show count and results"]
    F --> G
```

### [03_bank_transfer.py](practice/03_bank_transfer.py) — Keep balances consistent

After transferring 300, Amit has 700 and Neha has 800. A missing receiver rolls back the sender’s debit.

```mermaid
flowchart TD
    A{"Positive amount and different accounts?"} -->|No| B["Raise ValueError before writing"]
    A -->|Yes| C{"Sender debited?"}
    C -->|No| D["Raise error and roll back"]
    C -->|Yes| E{"Receiver credited?"}
    E -->|No| D
    E -->|Yes| F["Commit both changes"]
```

### [04_employee_stats.py](practice/04_employee_stats.py) — Compare salaries

The subquery compares each salary with the average across all six employees. Asha, Bhavesh and Esha earn more than that average.

```mermaid
flowchart TD
    A["Seed three departments and six employees"] --> B["Join and group by department ID"]
    B --> C["Rank departments by average salary"]
    C --> D["Calculate overall average"]
    D --> E["List above-average earners"]
    E --> F["Reject department 99"]
```

### [students_repo.py](practice/students_repo.py) — Store Student objects

`StudentRepository` defaults to an in-memory database. SQLite assigns `id`, while callers use the unique `roll` to find a student.

```mermaid
flowchart TD
    A["Open connection and ensure table exists"] --> B{"Method"}
    B -->|add| C["Insert and assign lastrowid"]
    B -->|get or list_all| D["Convert rows to Student objects"]
    B -->|update_marks or delete| E["Return whether a row changed"]
    B -->|close| F["Close connection"]
```

### [test_students_repo.py](practice/test_students_repo.py) — Test the repository

Each of the 10 tests gets a fresh database. One test checks that a rejected marks update leaves the original score intact.

```mermaid
flowchart TD
    A["Create in-memory repo fixture"] --> B["Yield to one test"]
    B --> C["Check IDs, lookup and ordering"]
    B --> D["Check duplicate rolls and invalid marks"]
    B --> E["Check updates, deletion and missing rolls"]
    C --> F["Close repository"]
    D --> F
    E --> F
```

## Student Record Manager v3

### [main.py](mini_project/main.py) — Follow a menu choice

The command line reads input, asks for confirmation before deleting and displays results. It logs SQLite errors before returning to the menu.

```mermaid
flowchart TD
    A["Set up db.log"] --> B{"Menu choice"}
    B -->|0| C["Exit"]
    B -->|1 to 5| D["Add, list, find, update or delete"]
    B -->|6 to 8| E["Search, show topper or average by department"]
    B -->|9 or 10| F["Import or export JSON"]
    B -->|Invalid| G["Show invalid choice"]
    D --> H["Call Database for accepted input"]
    E --> H
    F --> H
    H --> I["Display result or handled error"]
    I --> B
    G --> B
```

### [db.py](mini_project/db.py) — Manage records and transactions

Use `with Database(...) as db` for each operation. A new student needs a positive integer roll, a nonblank name and finite marks from 0 to 100. A blank department becomes `General`.

```mermaid
flowchart TD
    A["Open SQLite and ensure students table exists"] --> B["Run operations inside the with block"]
    B --> C{"Did an exception leave the block?"}
    C -->|No| D["Commit"]
    C -->|Yes| E["Roll back"]
    D --> F["Close connection"]
    E --> F
```

- **Reports** use the lowest roll to break ties for highest marks and group department names case-insensitively.
- **Import** expects a JSON list. It counts skipped entries, including duplicate rolls, and keeps valid records.
- **Export** writes records in roll order and replaces the contents of `students_export.json`.

### [test_db.py](mini_project/test_db.py) — Verify persistence and rollback

The 22 cases use temporary files. Reopening the database after a forced exception checks that the pending insert was rolled back.

```mermaid
flowchart TD
    A["Create a temporary database path"] --> B["Start empty or seed sample records"]
    B --> C["Check validation, changes and search"]
    B --> D["Check ties and department averages"]
    B --> E["Raise an error and reopen the database"]
    E --> F["Confirm the new roll is absent"]
    B --> G["Test JSON round trip and bad input"]
```

## Mini project output

![Student Record Manager terminal output](assets/mini_project-main-file-output.png)

## Skills Gained

SQL fundamentals, secure database access, transaction handling, data modeling, database testing.

## Author

Tejas — ECE student | Python Learning Journey
