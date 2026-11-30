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

Before running the project, make sure the following are installed:

- MySQL Server
- Python 3.10 or newer
- A MySQL client such as:
  - MySQL Workbench (recommended)
  - VS Code Database Client JDBC Extension
  - MySQL Command Line Client

Verify that Python is installed:

### Windows

```powershell
py --version
```

### macOS/Linux

```bash
python3 --version
```

Verify that MySQL is installed:

```bash
mysql --version
```

---

## 1. Create the Database

Navigate to the repository folder containing:

```text
schema.sql
data.sql
queries.sql
app.py
requirements.txt
```

### Option A: Using MySQL Workbench (Recommended)

1. Open MySQL Workbench and connect to your local MySQL server.
2. Open `schema.sql`.
3. Execute the entire script.
4. Open `data.sql`.
5. Execute the entire script.
6. Refresh the Schemas panel.

You should now see:

```text
group_7
```

with all project tables.

### Option B: Using the MySQL Command Line

#### Windows Command Prompt (cmd)

Open Command Prompt, navigate to the repository folder, and run:

```cmd
mysql -u root -p < schema.sql
mysql -u root -p < data.sql
```

#### macOS/Linux Terminal

```bash
mysql -u root -p < schema.sql
mysql -u root -p < data.sql
```

#### Windows PowerShell

PowerShell does not support MySQL input redirection (`<`) the same way as Command Prompt.

Instead:

```powershell
mysql -u root -p
```

Then execute:

```sql
source schema.sql;
source data.sql;
```

Alternatively, use MySQL Workbench as described above.

### Database Reset

Running `schema.sql` drops and recreates the `group_7` database.

Running `data.sql` reloads the sample data.

Always run both scripts together when resetting the database. Running `data.sql` by itself may result in duplicate key errors.

---

## 2. Run the D4 Queries

### MySQL Workbench

Open:

```text
queries.sql
```

and execute the script.

### Command Line

```bash
mysql -u root -p -t < queries.sql
```

---

## 3. Create and Activate a Python Virtual Environment

Open a terminal in the repository folder.

Before continuing, verify that you are in the correct folder:

### Windows

```powershell
dir
```

### macOS/Linux

```bash
ls
```

You should see:

```text
app.py
requirements.txt
schema.sql
data.sql
queries.sql
```

If you do not see these files, navigate into the repository folder before proceeding.

### Windows

Create the virtual environment:

```powershell
py -m venv .venv
```

Activate it:

```powershell
.\.venv\Scripts\Activate.ps1
```

If you receive the error:

```text
running scripts is disabled on this system
```

run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Then activate the environment again:

```powershell
.\.venv\Scripts\Activate.ps1
```

A successful activation will look similar to:

```text
(.venv) PS C:\...
```

> **Note:** On many Windows systems, `py` works even when `python` does not. If `python` is not recognized, use `py` instead.

### macOS/Linux

Create the virtual environment:

```bash
python3 -m venv .venv
```

Activate it:

```bash
source .venv/bin/activate
```

A successful activation will look similar to:

```text
(.venv) user@computer %
```

---

## 4. Install Dependencies

After activating the virtual environment:

```bash
pip install -r requirements.txt
```

If you receive:

```text
Could not open requirements file
```

verify that you are in the repository folder and that `requirements.txt` is present.

---

## 5. Configure the Database Connection

The application reads connection settings from environment variables.

Only the MySQL root password is required. All other values default to:

```text
DB_HOST=127.0.0.1
DB_PORT=3306
DB_USER=root
DB_NAME=group_7
```

### Windows PowerShell

```powershell
$env:DB_PASSWORD="your_mysql_root_password"
```

Optional:

```powershell
$env:DB_HOST="127.0.0.1"
$env:DB_PORT="3306"
$env:DB_USER="root"
$env:DB_NAME="group_7"
```

### macOS/Linux

```bash
export DB_PASSWORD="your_mysql_root_password"
```

Optional:

```bash
export DB_HOST=127.0.0.1
export DB_PORT=3306
export DB_USER=root
export DB_NAME=group_7
```

---

## 6. Run the Application

### Windows

```powershell
py app.py
```

or

```powershell
python app.py
```

### macOS/Linux

```bash
python3 app.py
```

If the application starts successfully, you should see output similar to:

```text
Running on http://127.0.0.1:5001
```

Open the following URL in your browser:

```text
http://127.0.0.1:5001
```

Press `Ctrl + C` in the terminal to stop the application.

---

## Troubleshooting

### `Python was not found`

**Windows**

Try:

```powershell
py --version
```

and use:

```powershell
py
```

instead of:

```powershell
python
```

for all commands.

---

### `source is not recognized`

You are using Windows PowerShell.

Use:

```powershell
.\.venv\Scripts\Activate.ps1
```

instead of:

```bash
source .venv/bin/activate
```

---

### `Running scripts is disabled on this system`

Run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Then activate the virtual environment again:

```powershell
.\.venv\Scripts\Activate.ps1
```

---

### `Could not open requirements.txt`

Make sure you are in the repository folder and can see:

```text
app.py
requirements.txt
schema.sql
data.sql
queries.sql
```

before running:

```bash
pip install -r requirements.txt
```

---

### MySQL displays `mysql>` or `->`

Commands such as:

```bash
mysql -u root -p < schema.sql
```

must be run from a terminal, not from inside the MySQL prompt.

Exit MySQL first:

```sql
exit
```

Then run the command from Command Prompt, Terminal, or PowerShell.

---

### Cannot Connect to MySQL

Verify that:

1. MySQL Server is running.
2. The `group_7` database was created successfully.
3. The password provided in `DB_PASSWORD` matches your MySQL root password.
4. You can log in manually:

```bash
mysql -u root -p
```

If login succeeds, the application should be able to connect using the same credentials.
 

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
 
