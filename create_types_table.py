import pyodbc
from config import CONNECTION_STRING

def create_types_table():
    conn = pyodbc.connect(CONNECTION_STRING)
    cursor = conn.cursor()
    
    try:
        # Create Table if not exists
        cursor.execute("""
            IF NOT EXISTS (SELECT * FROM sysobjects WHERE name='RecruitmentEventTypes' AND xtype='U')
            BEGIN
                CREATE TABLE RecruitmentEventTypes (
                    TypeID INT IDENTITY(1,1) PRIMARY KEY,
                    TypeName NVARCHAR(100) NOT NULL,
                    Color NVARCHAR(50) NOT NULL,
                    Icon NVARCHAR(50) NOT NULL
                );
                PRINT 'Table RecruitmentEventTypes created successfully.';
                
                -- Seed Default Types
                INSERT INTO RecruitmentEventTypes (TypeName, Color, Icon) VALUES 
                (N'ملاحظة', '#10b981', N'📝'),
                (N'موعد', '#8b5cf6', N'🤝'),
                (N'مقابلة', '#3b82f6', N'👔'),
                (N'اجتماع', '#f59e0b', N'👥');
                PRINT 'Default types seeded.';
            END
            ELSE
            BEGIN
                PRINT 'Table RecruitmentEventTypes already exists.';
            END
        """)
        
        # Optional: Add TypeID column to RecruitmentCalendar if not exists (for linking)
        # But for now, let's keep it simple and just use the dynamic types in UI
        # Or should we migrate existing data? 
        # The prompt says "I can add types". 
        # Current app uses 'Note' and 'Appointment' raw strings. 
        # We should probably update the backend to valid specific types or just allow any string?
        # Let's keep it loose for now (store TypeName string in EventType column) to avoid breaking changes.
        
        conn.commit()
    except Exception as e:
        print(f"Error creating table: {e}")
    finally:
        conn.close()

if __name__ == "__main__":
    create_types_table()
