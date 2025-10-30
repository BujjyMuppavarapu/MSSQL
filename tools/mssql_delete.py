# tools/mssql_delete.py
from db import get_connection
from typing import Dict, Any

def delete_row(table: str, condition: Dict[str, Any]):
    """
    Deletes row(s) from a table based on a condition.
    - table: The name of the table to delete from.
    - condition: A dictionary specifying the WHERE clause (e.g., {"id": 5}).
    """
    conn = cursor = None
    try:
        conn = get_connection()
        cursor = conn.cursor()
        where_clause = " AND ".join([f"[{k}] = ?" for k in condition.keys()])
        sql = f"DELETE FROM {table} WHERE {where_clause}"
        cursor.execute(sql, list(condition.values()))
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
