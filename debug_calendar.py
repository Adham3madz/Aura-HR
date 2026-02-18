import pyodbc
from config import CONNECTION_STRING
from datetime import datetime

def test_insert():
    try:
        conn = pyodbc.connect(CONNECTION_STRING)
        cursor = conn.cursor()
        
        # 1. Check if table exists
        cursor.execute("SELECT * FROM INFORMATION_SCHEMA.TABLES WHERE TABLE_NAME = 'RecruitmentCalendar'")
        if not cursor.fetchone():
            print("❌ Table 'RecruitmentCalendar' does not exist!")
            return

        # 2. Try Insert
        try:
            # Assuming UserID 1 exists (Admin)
            sql = """
                INSERT INTO RecruitmentCalendar (UserID, Title, Description, EventDate, EventType, CreatedAt)
                VALUES (?, ?, ?, ?, ?, GETDATE())
            """
            params = (1, 'Test Event', 'Test Description', datetime.now(), 'Note')
            print(f"Executing: {sql} with {params}")
            
            cursor.execute(sql, params)
            conn.commit()
            print("✅ Insert Successful!")
            
            # 3. Clean up
            # cursor.execute("DELETE FROM RecruitmentCalendar WHERE Title = 'Test Event'")
            # conn.commit()
            
        except Exception as e:
            print(f"❌ Insert Failed: {e}")
            
        conn.close()
    except Exception as e:
        print(f"❌ Connection Failed: {e}")

if __name__ == "__main__":
    test_insert()
