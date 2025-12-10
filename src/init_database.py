"""
Database Initialization Script
This script creates the SQLite database and populates it from CSV files
"""
import sqlite3
import pandas as pd
import os

DB_NAME = "playdate.db"

def create_database_from_csvs():
    """
    Creates SQLite database and populates it from CSV files
    """
    print("🔄 Starting database initialization...")
    
    # Define CSV file paths (in current directory)
    csv_files = {
        'users': 'USER-DATA.csv',
        'pets': 'PET-DATA.csv', 
        'locations': 'MEETUP_LOCATIONS.csv'
    }
    
    # Check if CSV files exist
    for table_name, csv_file in csv_files.items():
        if not os.path.exists(csv_file):
            print(f"❌ ERROR: {csv_file} not found in current directory!")
            print(f"   Please make sure all CSV files are in the same folder as this script.")
            return False
    
    try:
        # Connect to database (creates it if doesn't exist)
        conn = sqlite3.connect(DB_NAME)
        print(f"✅ Connected to database: {DB_NAME}")
        
        # Read and load each CSV
        for table_name, csv_file in csv_files.items():
            print(f"\n📊 Loading {csv_file}...")
            df = pd.read_csv(csv_file)
            print(f"   Columns: {list(df.columns)}")
            print(f"   Rows: {len(df)}")
            
            # Load into SQLite
            df.to_sql(table_name, conn, if_exists='replace', index=False)
            print(f"✅ Created table '{table_name}' with {len(df)} rows")
        
        # Verify tables were created
        cursor = conn.cursor()
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
        tables = cursor.fetchall()
        print(f"\n✅ Database tables created: {[t[0] for t in tables]}")
        
        # Show sample data
        print("\n📋 Sample data from each table:")
        for table_name in ['users', 'pets', 'locations']:
            cursor.execute(f"SELECT * FROM {table_name} LIMIT 1")
            row = cursor.fetchone()
            if row:
                print(f"   {table_name}: {len(row)} columns")
        
        conn.close()
        print(f"\n🎉 Database initialization complete! Database saved as '{DB_NAME}'")
        return True
        
    except Exception as e:
        print(f"❌ Error during database creation: {e}")
        import traceback
        traceback.print_exc()
        return False


def verify_database():
    """
    Verifies database structure and content
    """
    print("\n🔍 Verifying database...")
    
    if not os.path.exists(DB_NAME):
        print(f"❌ Database '{DB_NAME}' not found!")
        return False
    
    try:
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        
        # Check tables
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
        tables = [t[0] for t in cursor.fetchall()]
        
        if not tables:
            print("❌ Database is empty! No tables found.")
            conn.close()
            return False
        
        print(f"✅ Found tables: {tables}")
        
        # Count rows in each table
        for table in tables:
            cursor.execute(f"SELECT COUNT(*) FROM {table}")
            count = cursor.fetchone()[0]
            print(f"   {table}: {count} rows")
        
        conn.close()
        return True
        
    except Exception as e:
        print(f"❌ Error verifying database: {e}")
        return False


if __name__ == "__main__":
    print("=" * 60)
    print("🐾 Pet Playdate Matcher - Database Setup")
    print("=" * 60)
    
    # Check if database already exists
    if os.path.exists(DB_NAME):
        response = input(f"\n⚠️  Database '{DB_NAME}' already exists. Recreate it? (yes/no): ")
        if response.lower() != 'yes':
            print("Skipping database creation.")
            verify_database()
            exit(0)
    
    # Create database from CSVs
    success = create_database_from_csvs()
    
    if success:
        verify_database()
        print("\n✅ Ready to use! You can now run your app.py")
    else:
        print("\n❌ Database setup failed. Please check the errors above.")
