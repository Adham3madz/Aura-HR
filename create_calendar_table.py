import pyodbc
from config import CONNECTION_STRING

def create_calendar_table():
    conn = pyodbc.connect(CONNECTION_STRING)
    cursor = conn.cursor()
    
    try:
        cursor.execute("""
            IF NOT EXISTS (SELECT * FROM sysobjects WHERE name='RecruitmentCalendar' AND xtype='U')
            BEGIN
                CREATE TABLE RecruitmentCalendar (
                    EventID INT IDENTITY(1,1) PRIMARY KEY,
                    UserID INT NOT NULL,
                    Title NVARCHAR(255) NOT NULL,
                    Description NVARCHAR(MAX),
                    EventDate DATETIME NOT NULL,
                    EventType NVARCHAR(50) NOT NULL, -- 'Note', 'Appointment'
                    CreatedAt DATETIME DEFAULT GETDATE(),
                    FOREIGN KEY (UserID) REFERENCES Users(UserID)
                );
                PRINT 'Table RecruitmentCalendar created successfully.';
            END
            ELSE
            BEGIN
                PRINT 'Table RecruitmentCalendar already exists.';
            END
        """)
        conn.commit()
    except Exception as e:
        print(f"Error creating table: {e}")
    finally:
        conn.close()

if __name__ == "__main__":
    create_calendar_table()
