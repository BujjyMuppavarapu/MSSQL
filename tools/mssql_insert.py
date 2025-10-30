# tools/mssql_insert.py
from db import get_connection
from typing import Dict, Any

def insert_row(table: str, data: Dict[str, Any]) -> Dict[str, Any]:
    """
    data: {"col1": value1, "col2": value2}
    """
    conn = cursor = None
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cols = ", ".join([f"[{c}]" for c in data.keys()])
        placeholders = ", ".join(["?"] * len(data))
        values = list(data.values())
        sql = f"INSERT INTO {table} ({cols}) VALUES ({placeholders})"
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
