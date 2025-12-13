# All Functions for Managing Cyber Incidents

import pandas as pd
from app.data.db import connect_database
from pathlib import Path

DATA_DIR = Path("DATA")
DB_PATH = Path("DATA") / "intelligence_platform.db"

def insert_datasets_metadata(dataset, source, last_updated, record_count, file_size_mb, uploaded_by):
    """Insert new datasets metadata."""
    conn = connect_database(db_path=DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO datasets_metadata 
        (dataset_name, source, last_updated, record_count, file_size_mb, uploaded_by)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (dataset, source, last_updated, record_count, file_size_mb, uploaded_by))
    conn.commit()
    dataset_metadata_id = cursor.lastrowid
    conn.close()
    return dataset_metadata_id

def get_all_datasets_metadata():
    """Get all incidents as DataFrame."""
    conn = connect_database(db_path=DB_PATH)
    df = pd.read_sql_query(
        "SELECT * FROM datasets_metadata ORDER BY id DESC",
        conn
    )
    conn.close()
    return df

def update_datasets_metadata_status(incident_id, record_count):
    """
    Update the dataset metadata info

    Args:
        incident_id: ID of the incident to update
        new_status: New status value (string)

    Returns:
        int: Number of rows updated
    """
    conn = connect_database(db_path=DB_PATH)
    
    sql = "UPDATE datasets_metadata SET record_count = ? WHERE id = ?"

    try:
        cur = conn.cursor()
        cur.execute(sql, (record_count, incident_id))
        conn.commit()
        conn.close()
        return cur.rowcount
    except Exception as e:
        raise RuntimeError(f"Error updating incident status: {e}")

def delete_datasets_metadata(incident_id):
    """
    Delete an datasets metadata info from the database.

    Args:
        conn: Database connection object
        incident_id: ID of the incident to delete

    Returns:
        int: Number of rows deleted
    """
    conn = connect_database(db_path=DB_PATH)
    
    sql = "DELETE FROM datasets_metadata WHERE id = ?"

    try:
        cur = conn.cursor()
        cur.execute(sql, (incident_id,))
        conn.commit()
        return cur.rowcount
    except Exception as e:
        raise RuntimeError(f"Error deleting incident: {e}")