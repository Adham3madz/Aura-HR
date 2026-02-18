
import pyodbc
from config import CONNECTION_STRING

def list_departments():
    try:
        conn = pyodbc.connect(CONNECTION_STRING)
        cursor = conn.cursor()
        
        print("--- DEPARTMENTS TABLE ---")
        cursor.execute("SELECT DEPTID, DEPTNAME FROM [AURAHR].[dbo].[DEPARTMENTS]")
        rows = cursor.fetchall()
        for row in rows:
            print(f"ID: {row.DEPTID}, Name: {row.DEPTNAME}")
            
        print("\n--- DISTINCT DEFAULTDEPTID FROM USERINFO ---")
        cursor.execute("SELECT DISTINCT DEFAULTDEPTID FROM [AURAHR].[dbo].[USERINFO] WHERE IsActive = 1")
        rows = cursor.fetchall()
        for row in rows:
            print(f"Active User Dept ID: {row.DEFAULTDEPTID}")

        conn.close()
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    import sys
    # Redirect stdout to a file with utf-8 encoding
    sys.stdout = open("dept_list_utf8.txt", "w", encoding="utf-8")
    list_departments()

