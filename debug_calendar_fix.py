import pyodbc
from config import CONNECTION_STRING
from datetime import datetime

def test_insert_fix():
    conn = None
    try:
        conn = pyodbc.connect(CONNECTION_STRING)
        cursor = conn.cursor()
        
        # 1. Get a valid UserID
        cursor.execute("SELECT TOP 1 UserID FROM Users")
        row = cursor.fetchone()
        if not row: return
        user_id = row.UserID

        # 2. Try Insert with DateTime OBJECT (Logic we will implement in app.py)
        # Parse the string first
        raw_date_str = datetime.now().strftime('%Y-%m-%dT%H:%M')
        print(f"Raw Input: {raw_date_str}")
        
        # FIX: Parse to object
        try:
             dt_object = datetime.strptime(raw_date_str, '%Y-%m-%dT%H:%M')
        except ValueError:
             # Try with seconds just in case
             dt_object = datetime.strptime(raw_date_str, '%Y-%m-%dT%H:%M:%S')

        print(f"Parsed Object: {dt_object}")
        
        sql = """
            INSERT INTO RecruitmentCalendar (UserID, Title, Description, EventDate, EventType, CreatedAt)
            VALUES (?, ?, ?, ?, ?, GETDATE())
        """
        
        try:
            params = (user_id, 'Test Event Fixed', 'Should work now', dt_object, 'Note')
            cursor.execute(sql, params)
            print("✅ Insert Fixed Successful!")
            
            # Cleanup
            cursor.execute("DELETE FROM RecruitmentCalendar WHERE Title = 'Test Event Fixed'")
            
        except Exception as e:
            print(f"❌ Insert Fixed Failed: {e}")

        conn.commit()
        
    except Exception as e:
        print(f"❌ Connection/Error: {e}")
    finally:
        if conn: conn.close()

if __name__ == "__main__":
    test_insert_fix()
