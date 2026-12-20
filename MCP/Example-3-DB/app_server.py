
import sqlite3
import json
from pathlib import Path
from contextlib import closing
from mcp.server.fastmcp import FastMCP

# Initialize MCP Server
mcp = FastMCP("Employee Management SQLite Server",host="127.0.0.1",
    port=8001)

# SQLite database in the project folder
SQLITE_DB = str(Path(__file__).with_name("company.db"))


# CREATE SQLITE TABLE
def create_sql_table():
    with closing(sqlite3.connect(SQLITE_DB)) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS employees (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                role TEXT NOT NULL,
                salary REAL NOT NULL
            )
        """)
        conn.commit()


# 1. INSERT EMPLOYEE
@mcp.tool()
def insert_employee(name: str, role: str, salary: float) -> str:
    """Insert a new employee into SQLite database."""

    with closing(sqlite3.connect(SQLITE_DB)) as conn:
        cursor = conn.execute(
            "INSERT INTO employees (name, role, salary) VALUES (?, ?, ?)",
            (name, role, salary)
        )
        conn.commit()

    return json.dumps({
        "message": "Employee inserted successfully",
        "id": cursor.lastrowid,
        "name": name
    })


# 2. GET ALL EMPLOYEES
@mcp.tool()
def get_employees() -> str:
    """Get all employees from SQLite database."""

    with closing(sqlite3.connect(SQLITE_DB)) as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute(
            "SELECT * FROM employees ORDER BY id"
        ).fetchall()

    return json.dumps(
        [dict(row) for row in rows],
        default=str
    )


# 3. GET EMPLOYEE BY ID
@mcp.tool()
def get_employee_by_id(employee_id: int) -> str:
    """Get an employee by employee ID."""

    with closing(sqlite3.connect(SQLITE_DB)) as conn:
        conn.row_factory = sqlite3.Row
        row = conn.execute(
            "SELECT * FROM employees WHERE id = ?",
            (employee_id,)
        ).fetchone()

    if row is None:
        return json.dumps({
            "message": "Employee not found"
        })

    return json.dumps(dict(row))


# 4. UPDATE EMPLOYEE
@mcp.tool()
def update_employee(
    employee_id: int,
    name: str,
    role: str,
    salary: float
) -> str:
    """Update an existing employee's details."""

    with closing(sqlite3.connect(SQLITE_DB)) as conn:
        cursor = conn.execute(
            """
            UPDATE employees
            SET name = ?, role = ?, salary = ?
            WHERE id = ?
            """,
            (name, role, salary, employee_id)
        )
        conn.commit()

    if cursor.rowcount == 0:
        return json.dumps({
            "message": "Employee not found"
        })

    return json.dumps({
        "message": "Employee updated successfully",
        "id": employee_id
    })


# 5. DELETE EMPLOYEE
@mcp.tool()
def delete_employee(employee_id: int) -> str:
    """Delete an employee using employee ID."""

    with closing(sqlite3.connect(SQLITE_DB)) as conn:
        cursor = conn.execute(
            "DELETE FROM employees WHERE id = ?",
            (employee_id,)
        )
        conn.commit()

    if cursor.rowcount == 0:
        return json.dumps({
            "message": "Employee not found"
        })

    return json.dumps({
        "message": "Employee deleted successfully",
        "id": employee_id
    })


# START MCP SERVER
if __name__ == "__main__":

    create_sql_table()

    print("SQLite Employee Management MCP Server Started")
    print("Database:", SQLITE_DB)

    mcp.run(transport="streamable-http")
