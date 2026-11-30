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

## 1. Create the database
 
From this folder:
 
```bash
mysql -u root -p < schema.sql
mysql -u root -p < data.sql
```
 
Running both again at any time resets the database to the original data. Run them as a pair:
`schema.sql` drops and recreates `group_7`, and `data.sql` on its own would fail with duplicate keys.
 
To run the D4 queries:
 
```bash
mysql -u root -p -t < queries.sql
```
 
## 2. Install the front end
 
```bash
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```
 
## 3. Configure the connection
 
The app reads the connection from environment variables. Only the password is required; the others default to
the values shown.
 
```bash
export DB_PASSWORD='your_mysql_root_password'   # Windows PowerShell: $env:DB_PASSWORD='...'
# optional:
export DB_HOST=127.0.0.1
export DB_PORT=3306
export DB_USER=root
export DB_NAME=group_7
```
 
## 4. Run
 
```bash
python3 app.py
```
 
Open http://127.0.0.1:5001 in a browser.
Press Ctrl+C in the terminal to stop the app.
 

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
 