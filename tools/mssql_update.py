# tools/mssql_update.py
from db import get_connection
from typing import Dict, Any

def update_row(table: str, data: Dict[str, Any], condition: Dict[str, Any]) -> Dict[str, Any]:
    """
    Updates row(s) in a table based on a condition.
    - table: The name of the table to update.
    - data: A dictionary of columns to update and their new values.
    - condition: A dictionary specifying the WHERE clause (e.g., {"id": 5}).
    """
    conn = cursor = None
    try:
        conn = get_connection()
        cursor = conn.cursor()
        set_clause = ", ".join([f"[{k}] = ?" for k in data.keys()])
        where_clause = " AND ".join([f"[{k}] = ?" for k in condition.keys()])
        values = list(data.values()) + list(condition.values())

        sql = f"UPDATE {table} SET {set_clause} WHERE {where_clause}"
        cursor.execute(sql, values)
        conn.commit()
        return {"status": "success", "rows_affected": cursor.rowcount}
    except Exception as e:
        return {"status": "error", "message": str(e)}
    finally:
        try:
            if cursor: cursor.close()
            if conn: conn.close()
        except:
            pass
