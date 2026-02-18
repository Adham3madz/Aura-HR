import pyodbc
from config import CONNECTION_STRING
from datetime import datetime

def test_insert_smart():
    conn = None
    try:
        conn = pyodbc.connect(CONNECTION_STRING)
        cursor = conn.cursor()
        
        # 1. Get a valid UserID
        cursor.execute("SELECT TOP 1 UserID, Username FROM Users")
        row = cursor.fetchone()
        if not row:
            print("❌ No users found in 'Users' table!")
            return
            
        user_id = row.UserID
        username = row.Username
        print(f"✅ Found User: {username} (ID: {user_id})")

        # 2. Try Insert with String Date (simulate frontend)
        date_str = datetime.now().strftime('%Y-%m-%dT%H:%M') # Frontend format
        
        sql = """
            INSERT INTO RecruitmentCalendar (UserID, Title, Description, EventDate, EventType, CreatedAt)
            VALUES (?, ?, ?, ?, ?, GETDATE())
        """
        # Testing with 'Note'
        try:
            params = (user_id, 'Test Event via Script', 'Description here', date_str, 'Note')
            print(f"Attempting Insert: {params}")
            cursor.execute(sql, params)
            print("✅ Insert 1 (Note) Successful!")
        except Exception as e:
            print(f"❌ Insert 1 Failed: {e}")

        conn.commit()
        
    except Exception as e:
        print(f"❌ Connection/Error: {e}")
    finally:
        if conn: conn.close()

if __name__ == "__main__":
    test_insert_smart()
