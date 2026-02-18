
import pyodbc
from config import CONNECTION_STRING
import pandas as pd

def check_shift_distribution():
    try:
        conn = pyodbc.connect(CONNECTION_STRING)
        
        sql = """
        SELECT WorkShiftHours, COUNT(*) as UserCount
        FROM USERINFO 
        WHERE IsActive = 1
        GROUP BY WorkShiftHours
        ORDER BY WorkShiftHours
        """
        
        print("--- WorkShiftHours Distribution ---")
        df = pd.read_sql(sql, conn)
        print(df)
        
        print("\n--- Users with NULL WorkShiftHours ---")
        cursor = conn.cursor()
        null_count = cursor.execute("SELECT COUNT(*) FROM USERINFO WHERE IsActive=1 AND WorkShiftHours IS NULL").fetchone()[0]
        print(f"Count: {null_count}")

        conn.close()
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    import sys
    sys.stdout = open("shift_dist_utf8.txt", "w", encoding="utf-8")
    check_shift_distribution()
