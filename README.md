CS480_Group7: Kidris Law Offices Database

CS 480 Database Systems, Fall 2026, Team 7: Kaitlyn Aquino, Elizabeth Cardoso, Kike Idris, Aiden Pina-Ontiveros

## Repository contents
 
| File | What it is |
|---|---|
| `schema.sql` | Creates the `group_7` database and its 9 tables (D3) |
| `data.sql` | Sample data, 20+ rows in each main table (D3) |
| `queries.sql` | The 12 D4 queries, each labeled with the requirement it answers |
| `app.py` | Front end (D5) |
| `requirements.txt` | Python packages the front end needs |
| `docs/` | D1–D5 PDFs |

## Prerequisites

Before running the project, install the following:

### Required Software

- MySQL Server
- MySQL Workbench
- Python 3.10 or newer
- Visual Studio Code

### Verify Python Installation

#### Windows (PowerShell)

```powershell
py --version
```

#### macOS

```bash
python3 --version
```

### Verify MySQL Installation

```bash
mysql --version
```

---

## Project Setup Overview

This project uses two applications:

### MySQL Workbench

Used for:

- Creating the database
- Loading sample data
- Running and testing SQL queries

### VS Code

Used for:

- Creating the Python virtual environment
- Installing project dependencies
- Setting environment variables
- Running the Flask application

---

## 1. Create the Database (MySQL Workbench)

Open MySQL Workbench and connect to your local MySQL server.

### Create the Schema

1. Open `schema.sql`.
2. Execute the entire script.

### Load Sample Data

1. Open `data.sql`.
2. Execute the entire script.

### Verify the Database

Execute:

```sql
SHOW DATABASES;
```

You should see:

```text
group_7
```

Then execute:

```sql
USE group_7;
SHOW TABLES;
```

to verify that the tables were created successfully.

### Resetting the Database

Running `schema.sql` drops and recreates the `group_7` database.

Running `data.sql` reloads the original sample data.

If you need a clean database, run both scripts again in this order:

1. `schema.sql`
2. `data.sql`

---

## 2. Run the D4 Queries (MySQL Workbench)

Open:

```text
queries.sql
```

and execute the script.

The query results will appear in the MySQL Workbench Results Grid.

---

## 3. Open the Project in VS Code

Open the repository folder in VS Code.

The project directory should contain:

```text
app.py
requirements.txt
schema.sql
data.sql
queries.sql
```

Open a terminal:

```text
Terminal → New Terminal
```

All remaining steps are performed in the VS Code terminal.

---

## 4. Create the Python Virtual Environment (VS Code Terminal)

### Windows

Create the virtual environment:

```powershell
py -m venv .venv
```

If PowerShell blocks script execution, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Activate the virtual environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

Successful activation should display something similar to:

```text
(.venv) PS C:\path\to\project>
```

### macOS

Create the virtual environment:

```bash
python3 -m venv .venv
```

Activate it:

```bash
source .venv/bin/activate
```

Successful activation should display something similar to:

```text
(.venv) user@computer %
```

---

## 5. Install Dependencies (VS Code Terminal)

After activating the virtual environment, run:

```bash
pip install -r requirements.txt
```

If `requirements.txt` cannot be found, verify that you opened the repository folder in VS Code and that the terminal is currently located in that folder.

---

## 6. Configure the Database Connection (VS Code Terminal)

The application reads database credentials from environment variables.

Only the MySQL root password is required.

### Windows

```powershell
$env:DB_PASSWORD="your_mysql_root_password"
```

### macOS

```bash
export DB_PASSWORD="your_mysql_root_password"
```

Optional settings (defaults shown below):

```text
DB_HOST=127.0.0.1
DB_PORT=3306
DB_USER=root
DB_NAME=group_7
```

---

## 7. Run the Application (VS Code Terminal)

### Windows

```powershell
py app.py
```

### macOS

```bash
python3 app.py
```

If the application starts successfully, the terminal will display something similar to:

```text
Running on http://127.0.0.1:5001
```

Open the following URL in your browser:

```text
http://127.0.0.1:5001
```

Press `Ctrl + C` in the VS Code terminal to stop the application.

---

## Troubleshooting

### PowerShell: `running scripts is disabled on this system`

Run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Then activate the virtual environment again:

```powershell
.\.venv\Scripts\Activate.ps1
```

---

### Windows: `Python was not found`

Verify Python is installed:

```powershell
py --version
```

Use:

```powershell
py
```

instead of:

```powershell
python
```

for all commands.

---

### `Could not open requirements.txt`

Verify:

1. The repository folder is open in VS Code.
2. The VS Code terminal is located in the repository root.
3. `requirements.txt` exists in the current directory.

---

### Cannot Connect to MySQL

Verify that:

1. MySQL Server is running.
2. `schema.sql` and `data.sql` were executed successfully.
3. The `group_7` database exists.
4. The password supplied in `DB_PASSWORD` matches your MySQL root password.
5. You can successfully connect through MySQL Workbench.

If MySQL Workbench can connect to the database, the application should be able to connect using the same credentials.
 

 ## Features
 
| # | Page | What it does | SQL |
|---|---|---|---|
| 1 | **Cases** (`/cases`) | Lists every row of the `cases` table, read live from MySQL | `SELECT … FROM cases` |
| 2 | **Search clients** (`/clients`) | User types part of a name; runs a parameterized `WHERE name LIKE %s` | D4 Q11 (QR9) |
| 3 | **Report** (`/report`) | Each client's most recent payment: 3-table join + `ROW_NUMBER() OVER (PARTITION BY …)` | D4 Q10 (QR6) |
| 4 | **Add payment** (`/payments/new`) | Inserts a row into `payment`, which has foreign keys to `cases` and `client`. On a violation it shows MySQL's error instead of crashing | `INSERT INTO payment …` (C6, C7) |
 
To see the insert form reject a row, try:
 
- case number `9999` → foreign key error (the case does not exist)
- amount `0` → CHECK constraint error (C7: amount must be > 0)
- a payment number that already exists → duplicate primary key error
Every query uses parameterized placeholders (`%s`) through `mysql-connector-python`. No ORM is used. Each page also
shows the SQL it ran.
 
