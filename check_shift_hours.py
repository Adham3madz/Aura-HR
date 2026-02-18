
import pyodbc
from config import CONNECTION_STRING

def check_userinfo_columns():
    try:
        conn = pyodbc.connect(CONNECTION_STRING)
        cursor = conn.cursor()
        
        print("--- USERINFO COLUMNS ---")
        cursor.execute("SELECT COLUMN_NAME FROM INFORMATION_SCHEMA.COLUMNS WHERE TABLE_NAME = 'USERINFO'")
        columns = [row.COLUMN_NAME for row in cursor.fetchall()]
        
        if 'WorkShiftHours' in columns:
            print("✅ 'WorkShiftHours' column FOUND.")
            print("\n--- SAMPLE DATA ---")
            cursor.execute("SELECT TOP 5 USERID, BADGENUMBER, WorkShiftHours FROM USERINFO WHERE WorkShiftHours IS NOT NULL")
            rows = cursor.fetchall()
            if rows:
                for row in rows:
                    print(f"User: {row.BADGENUMBER}, ShiftHours: {row.WorkShiftHours}")
            else:
                print("Column exists but found no non-null values in top rows.")
        else:
            print("❌ 'WorkShiftHours' column NOT FOUND.")
            print(f"Available columns: {columns}")

        conn.close()
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    import sys
    sys.stdout = open("check_shift_hours_utf8.txt", "w", encoding="utf-8")
    check_userinfo_columns()
