# All Functions for Managing Cyber Incidents

from pathlib import Path
import pandas as pd
from app.data.db import connect_database

DATA_DIR = Path("DATA")
DB_PATH = Path("DATA") / "intelligence_platform.db"

def insert_it_tickets(priority, status, description, assigned_to):
    """Insert new IT Ticket."""
    conn = connect_database(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO it_tickets 
        (priority, status, description, assigned_to)
        VALUES (?, ?, ?, ?)
    """, (priority, status, description, assigned_to))
    conn.commit()
    it_tickets_id = cursor.lastrowid
    conn.close()
    return it_tickets_id

def get_all_it_tickets():
    """Get all incidents as DataFrame."""
    conn = connect_database(DB_PATH)
    
    df = pd.read_sql_query(
        "SELECT * FROM it_tickets ORDER BY id DESC",
        conn
    )
    conn.close()
    return df

def update_it_tickets(incident_id, new_status):
    """
    Update the status of an IT Ticket.

    Args:
        incident_id: ID of the incident to update
        new_status: New status value (string)

    Returns:
        int: Number of rows updated
    """
    sql = "UPDATE it_tickets SET status = ? WHERE id = ?"
    conn = connect_database(db_path=DB_PATH)

    try:
        cur = conn.cursor()
        cur.execute(sql, (new_status, incident_id))
        conn.commit()
        conn.close()
        return cur.rowcount
    except Exception as e:
        raise RuntimeError(f"Error updating incident status: {e}")

def delete_it_tickets(incident_id):
    """
    Delete an it it ticket from the database.

    Args:
        incident_id: ID of the incident to delete

    Returns:
        int: Number of rows deleted
    """
    
    conn = connect_database(db_path=DB_PATH)
    sql = "DELETE FROM it_tickets WHERE id = ?"

    try:
        cur = conn.cursor()
        cur.execute(sql, (incident_id,))
        conn.commit()
        return cur.rowcount
    except Exception as e:
        raise RuntimeError(f"Error deleting incident: {e}")