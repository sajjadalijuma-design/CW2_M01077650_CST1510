# All Functions for Managing Cyber Incidents

import pandas as pd
from app.data.db import connect_database
from pathlib import Path

DATA_DIR = Path("DATA")
DB_PATH = Path("DATA") / "intelligence_platform.db"


def insert_incident(date, incident_type, severity, status, description, reported_by):
    """Insert new incident."""
    conn = connect_database(db_path=DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO cyber_incidents 
        (date, incident_type, severity, status, description, reported_by)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (date, incident_type, severity, status, description, reported_by))
    conn.commit()
    incident_id = cursor.lastrowid
    conn.close()
    return incident_id

def get_all_incidents():
    """Get all incidents as DataFrame."""
    conn = connect_database(db_path=DB_PATH)
    df = pd.read_sql_query(
        "SELECT * FROM cyber_incidents ORDER BY id DESC",
        conn
    )
    conn.close()
    return df

def update_incident_status(incident_id, new_status):
    """
    Update the status of an incident.

    Args:
        incident_id: ID of the incident to update
        new_status: New status value (string)

    Returns:
        int: Number of rows updated
    """
    conn = connect_database(db_path=DB_PATH)
    sql = "UPDATE cyber_incidents SET status = ? WHERE id = ?"

    try:
        cur = conn.cursor()
        cur.execute(sql, (new_status, incident_id))
        conn.commit()
        conn.close()
        return cur.rowcount
    except Exception as e:
        raise RuntimeError(f"Error updating incident status: {e}")
        conn.close()
    
    conn.close()

def delete_incident(incident_id):
    """
    Delete an incident from the database.

    Args:
        conn: Database connection object
        incident_id: ID of the incident to delete

    Returns:
        int: Number of rows deleted
    """
    conn = connect_database(db_path=DB_PATH)
    
    sql = "DELETE FROM cyber_incidents WHERE id = ?"

    try:
        cur = conn.cursor()
        cur.execute(sql, (incident_id,))
        conn.commit()
        conn.close()
        return cur.rowcount
    except Exception as e:
        raise RuntimeError(f"Error deleting incident: {e}")
