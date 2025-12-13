from pathlib import Path
import sqlite3
import os
import pandas as pd
from app.data.db import connect_database

DB_PATH = Path("DATA") / "intelligence_platform.db"
conn = connect_database(db_path = DB_PATH) 


def create_users_table(conn):
    """
    Create the users table if it doesn't exist.
    """
    cursor = conn.cursor()
    
    # SQL statement to create users table
    create_table_sql = """
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT NOT NULL UNIQUE,
        password_hash TEXT NOT NULL,
        role TEXT DEFAULT 'user',
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """
    
    cursor.execute(create_table_sql)
    conn.commit()
    print("✅ Users Table created successfully!")

def create_cyber_incidents_table(conn):
    """
    Create the cyber_incidents table if it doesn't exist.
    """
    cursor = conn.cursor()
    
    # SQL statement to create users table
    create_table_sql = """
    CREATE TABLE IF NOT EXISTS cyber_incidents (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        date TEXT,
        incident_type TEXT,
        severity TEXT,
        status TEXT,
        description TEXT,
        reported_by TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """
    
    cursor.execute(create_table_sql)
    conn.commit()
    print("✅ Cyber Incidents Table created successfully!")

def create_datasets_metadata_table(conn):
    """
    Create the datasets_metadata table if it doesn't exist.
    """
    cursor = conn.cursor()
    
    # SQL statement to create users table
    create_table_sql = """
    CREATE TABLE IF NOT EXISTS datasets_metadata (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        dataset_name TEXT NOT NULL,
        category TEXT,
        source TEXT,
        last_updated TEXT,
        record_count INTEGER,
        file_size_mb REAL,
        rows INTEGER,
        columns INTEGER,
        uploaded_by TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """
    
    cursor.execute(create_table_sql)
    conn.commit()
    print("✅ Datasets Metadata Table created successfully!")

def create_it_tickets_table(conn):
    """
    Create the it_tickets table if it doesn't exist.
    """
    cursor = conn.cursor()
    
    # SQL statement to create users table
    create_table_sql = """
    CREATE TABLE IF NOT EXISTS it_tickets (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        ticket_id UNIQUE,
        priority TEXT,
        status TEXT,
        category TEXT,
        subject TEXT,
        description TEXT,
        created_date TEXT,
        resolved_date TEXT,
        resolution_time TEXT,
        assigned_to TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """
    
    cursor.execute(create_table_sql)
    conn.commit()
    print("✅ Cyber Incidents Table created successfully!")

def create_all_tables(conn):
    """Create all tables."""
    create_users_table(conn)
    create_cyber_incidents_table(conn)
    create_datasets_metadata_table(conn)
    create_it_tickets_table(conn)

# CSV Loading Function

def load_csv_to_table(conn, csv_path, table_name):
    """Loads a CSV Path into a table using Pandas"""

    # Check if CSV File exists
    if not os.path.exists(csv_path):
        raise FileNotFoundError (f"CSV File not found: {csv_path}")
    
    try:
        # Read CSV using Pandas
        df = pd.read_csv(csv_path)

        # Insert Data in SQL Table
        df.to_sql(name = table_name, con = conn, if_exists = 'append', index = False)

        # Print success message and return row count
        row_count = len(df)
        print(f"Loading of {row_count} rows into table {table_name} is successful!")
        return row_count
    
    except Exception as e:
        raise RuntimeError(f"Failed to load CSV into table {table_name}, {e}")
    
