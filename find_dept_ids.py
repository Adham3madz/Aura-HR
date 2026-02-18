
import pyodbc
from config import CONNECTION_STRING
import pandas as pd

def find_likely_depts():
    conn = pyodbc.connect(CONNECTION_STRING)
    
    # helper
    def search(term):
        print(f"--- Searching for {term} ---")
        query = f"SELECT DISTINCT DEFAULTDEPTID, Title, (SELECT DEPTNAME FROM DEPARTMENTS WHERE DEPTID = USERINFO.DEFAULTDEPTID) as DName FROM USERINFO WHERE Title LIKE N'%{term}%' AND IsActive=1"
        try:
            df = pd.read_sql(query, conn)
            print(df)
        except Exception as e:
            print(e)

    terms = ['خباز', 'حجز', 'بليمان', 'bellman', 'Baker', 'Reservation']
    for t in terms:
        search(t)
        
    conn.close()

if __name__ == "__main__":
    import sys
    sys.stdout = open("dept_search_utf8.txt", "w", encoding="utf-8")
    find_likely_depts()
