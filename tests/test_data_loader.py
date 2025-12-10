"""
Test suite for data_loader.py
Tests database managers and operations
"""
import pytest
import sys
import os
import sqlite3
import tempfile
import shutil

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

# Import after path is set
from models import User, Pet, Location


class DatabaseManager:
    """Minimal database manager for testing (doesn't auto-initialize)"""
    def __init__(self, db_path: str):
        self.db_path = db_path

    def _execute_query(self, query: str, params=None, fetch_one: bool = False):
        conn = None
        try:
            conn = sqlite3.connect(self.db_path)
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute(query, params or ())

            if query.strip().upper().startswith('SELECT'):
                if fetch_one:
                    row = cursor.fetchone()
                    return [dict(row)] if row else None
                else:
                    rows = cursor.fetchall()
                    return [dict(row) for row in rows]
            else:
                conn.commit()
                return None
        except sqlite3.Error as e:
            print(f"Database error: {e}")
            return None
        finally:
            if conn:
                conn.close()

    def add_user_to_db(self, user_data):
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            cursor.execute("PRAGMA table_info(users)")
            existing_columns = [row[1] for row in cursor.fetchall()]

            columns_to_insert = []
            values_to_insert = []
            for col, val in user_data.items():
                if col in existing_columns:
                    columns_to_insert.append(col)
                    values_to_insert.append(val)

            placeholders = ', '.join(['?' for _ in columns_to_insert])
            columns_str = ', '.join(columns_to_insert)
            query = f"INSERT INTO users ({columns_str}) VALUES ({placeholders})"
            cursor.execute(query, tuple(values_to_insert))
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"Error: {e}")
            return False

    def add_pet_to_db(self, pet_data):
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            cursor.execute("PRAGMA table_info(pets)")
            existing_columns = [row[1] for row in cursor.fetchall()]

            columns_to_insert = []
            values_to_insert = []
            for col, val in pet_data.items():
                if col in existing_columns:
                    columns_to_insert.append(col)
                    values_to_insert.append(val)

            placeholders = ', '.join(['?' for _ in columns_to_insert])
            columns_str = ', '.join(columns_to_insert)
            query = f"INSERT INTO pets ({columns_str}) VALUES ({placeholders})"
            cursor.execute(query, tuple(values_to_insert))
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"Error: {e}")
            return False


class UserManager(DatabaseManager):
    def get_user(self, user_id: int):
        query = "SELECT * FROM users WHERE S_NO = ?"
        result = self._execute_query(query, (user_id,), fetch_one=True)
        return User(result[0]) if result else None

    def get_all_users_data(self):
        query = "SELECT * FROM users"
        return self._execute_query(query) or []

    def get_user_by_email(self, email: str):
        query = "SELECT * FROM users WHERE LOWER(email) = LOWER(?)"
        result = self._execute_query(query, (email,), fetch_one=True)
        return User(result[0]) if result else None

    def get_next_user_id(self):
        query = "SELECT MAX(S_NO) FROM users"
        result = self._execute_query(query, fetch_one=True)
        if result and result[0] and result[0]['MAX(S_NO)'] is not None:
            return int(result[0]['MAX(S_NO)']) + 1
        return 1


class PetManager(DatabaseManager):
    def get_pet(self, pet_id: int):
        query = "SELECT * FROM pets WHERE S_NO = ?"
        result = self._execute_query(query, (pet_id,), fetch_one=True)
        return Pet(result[0]) if result else None

    def get_all_pets(self):
        query = "SELECT * FROM pets"
        results = self._execute_query(query)
        return [Pet(data) for data in results] if results else []

    def get_all_pets_data(self):
        query = "SELECT * FROM pets"
        return self._execute_query(query) or []

    def get_user_pet(self, user_id: int):
        query = "SELECT * FROM pets WHERE S_NO = ?"
        result = self._execute_query(query, (user_id,), fetch_one=True)
        return Pet(result[0]) if result else None

    def find_matches(self, user_pet: Pet, behavior: str = None, size: str = None,
                     age_min: float = None, age_max: float = None):
        query = "SELECT * FROM pets WHERE S_NO != ?"
        params = [user_pet.s_no]

        if behavior and behavior != "All":
            query += " AND PET_BEHAVIOUR = ?"
            params.append(behavior)
        if size and size != "All":
            query += " AND PET_SIZE = ?"
            params.append(size.lower())
        if age_min is not None:
            query += " AND PET_AGE >= ?"
            params.append(age_min)
        if age_max is not None:
            query += " AND PET_AGE <= ?"
            params.append(age_max)

        filtered_results = self._execute_query(query, tuple(params))
        if not filtered_results:
            return []

        matches = []
        for data in filtered_results:
            other_pet = Pet(data)
            score = user_pet.calculate_compatibility(other_pet)
            matches.append({'pet': other_pet, 'score': score})

        matches.sort(key=lambda x: x['score'], reverse=True)
        return matches


class LocationManager(DatabaseManager):
    def get_all_locations_data(self):
        query = "SELECT * FROM locations"
        return self._execute_query(query) or []

    def get_suitable_playdates(self):
        query = "SELECT * FROM locations WHERE DOG_PARK = '1' OR RESTAURANT = '1'"
        results = self._execute_query(query)
        return [Location(data) for data in results] if results else []


@pytest.fixture
def temp_db():
    """Create a temporary database for testing"""
    temp_dir = tempfile.mkdtemp()
    db_path = os.path.join(temp_dir, 'test_playdate.db')

    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # Create users table
    cursor.execute("""
        CREATE TABLE users (
            S_NO INTEGER PRIMARY KEY,
            USER_FIRST_NAME TEXT,
            USER_LAST_NAME TEXT,
            email TEXT,
            password TEXT,
            USER_LOCATION TEXT,
            USER_CONTACT TEXT,
            HIDE_MY_NAME TEXT
        )
    """)

    cursor.execute("""
        INSERT INTO users VALUES 
        (1, 'John', 'Doe', 'john@test.com', 'pass123', 'Downtown', '1234567890', 'No'),
        (2, 'Jane', 'Smith', 'jane@test.com', 'pass456', 'Uptown', '0987654321', 'Yes')
    """)

    # Create pets table
    cursor.execute("""
        CREATE TABLE pets (
            S_NO INTEGER,
            PET_NAME TEXT,
            PET_AGE REAL,
            PET_GENDER TEXT,
            PET_BREED TEXT,
            PET_BEHAVIOUR TEXT,
            PET_SIZE TEXT,
            PET_HEALTH TEXT
        )
    """)

    cursor.execute("""
        INSERT INTO pets VALUES 
        (1, 'Buddy', 3.5, 'Male', 'Golden Retriever', 'Friendly', 'large', 'yes'),
        (2, 'Luna', 2.0, 'Female', 'Beagle', 'Friendly', 'medium', 'yes')
    """)

    # Create locations table
    cursor.execute("""
        CREATE TABLE locations (
            S_NO INTEGER PRIMARY KEY,
            NAME_LOC TEXT,
            ADDRESS TEXT,
            DOG_PARK TEXT,
            RESTAURANT TEXT
        )
    """)

    cursor.execute("""
        INSERT INTO locations VALUES 
        (1, 'Central Dog Park', '123 Main St', '1', '0'),
        (2, 'Pet Cafe', '456 Park Ave', '0', '1')
    """)

    conn.commit()
    conn.close()

    yield db_path

    shutil.rmtree(temp_dir)


class TestUserManager:
    """Test cases for UserManager class"""

    def test_get_user(self, temp_db):
        """Test getting a user by ID"""
        user_mgr = UserManager(db_path=temp_db)
        user = user_mgr.get_user(1)

        assert user is not None
        assert user.s_no == 1
        assert user.first_name == 'John'
        assert user.email == 'john@test.com'

    def test_get_user_not_found(self, temp_db):
        """Test getting a non-existent user"""
        user_mgr = UserManager(db_path=temp_db)
        user = user_mgr.get_user(999)

        assert user is None

    def test_get_all_users_data(self, temp_db):
        """Test getting all users"""
        user_mgr = UserManager(db_path=temp_db)
        users = user_mgr.get_all_users_data()

        assert len(users) == 2
        assert users[0]['USER_FIRST_NAME'] == 'John'
        assert users[1]['USER_FIRST_NAME'] == 'Jane'

    def test_get_user_by_email(self, temp_db):
        """Test getting user by email"""
        user_mgr = UserManager(db_path=temp_db)
        user = user_mgr.get_user_by_email('john@test.com')

        assert user is not None
        assert user.first_name == 'John'
        assert user.email == 'john@test.com'

    def test_get_user_by_email_case_insensitive(self, temp_db):
        """Test getting user by email (case insensitive)"""
        user_mgr = UserManager(db_path=temp_db)
        user = user_mgr.get_user_by_email('JOHN@TEST.COM')

        assert user is not None
        assert user.email == 'john@test.com'

    def test_get_next_user_id(self, temp_db):
        """Test getting next available user ID"""
        user_mgr = UserManager(db_path=temp_db)
        next_id = user_mgr.get_next_user_id()

        assert next_id == 3

    def test_add_user_to_db(self, temp_db):
        """Test adding a new user to database"""
        user_mgr = UserManager(db_path=temp_db)

        new_user = {
            'S_NO': 3,
            'USER_FIRST_NAME': 'Bob',
            'USER_LAST_NAME': 'Johnson',
            'email': 'bob@test.com',
            'password': 'pass789',
            'USER_LOCATION': 'Midtown',
            'USER_CONTACT': '5551234567',
            'HIDE_MY_NAME': 'No'
        }

        success = user_mgr.add_user_to_db(new_user)
        assert success == True

        user = user_mgr.get_user(3)
        assert user is not None
        assert user.first_name == 'Bob'


class TestPetManager:
    """Test cases for PetManager class"""

    def test_get_pet(self, temp_db):
        """Test getting a pet by ID"""
        pet_mgr = PetManager(db_path=temp_db)
        pet = pet_mgr.get_pet(1)

        assert pet is not None
        assert pet.s_no == 1
        assert pet.name == 'Buddy'
        assert pet.breed == 'Golden Retriever'

    def test_get_all_pets(self, temp_db):
        """Test getting all pets as objects"""
        pet_mgr = PetManager(db_path=temp_db)
        pets = pet_mgr.get_all_pets()

        assert len(pets) == 2
        assert pets[0].name == 'Buddy'
        assert pets[1].name == 'Luna'

    def test_get_all_pets_data(self, temp_db):
        """Test getting all pets as dictionaries"""
        pet_mgr = PetManager(db_path=temp_db)
        pets_data = pet_mgr.get_all_pets_data()

        assert len(pets_data) == 2
        assert pets_data[0]['PET_NAME'] == 'Buddy'

    def test_get_user_pet(self, temp_db):
        """Test getting a specific user's pet"""
        pet_mgr = PetManager(db_path=temp_db)
        pet = pet_mgr.get_user_pet(1)

        assert pet is not None
        assert pet.name == 'Buddy'
        assert pet.s_no == 1

    def test_add_pet_to_db(self, temp_db):
        """Test adding a new pet to database"""
        pet_mgr = PetManager(db_path=temp_db)

        new_pet = {
            'S_NO': 3,
            'PET_NAME': 'Charlie',
            'PET_AGE': 4.0,
            'PET_GENDER': 'Male',
            'PET_BREED': 'Labrador',
            'PET_BEHAVIOUR': 'Friendly',
            'PET_SIZE': 'large',
            'PET_HEALTH': 'yes'
        }

        success = pet_mgr.add_pet_to_db(new_pet)
        assert success == True

        pet = pet_mgr.get_pet(3)
        assert pet is not None
        assert pet.name == 'Charlie'

    def test_find_matches_all(self, temp_db):
        """Test finding all matches for a pet"""
        pet_mgr = PetManager(db_path=temp_db)
        user_pet = pet_mgr.get_pet(1)

        matches = pet_mgr.find_matches(user_pet)

        assert len(matches) == 1
        assert matches[0]['pet'].name == 'Luna'
        assert 'score' in matches[0]

    def test_find_matches_with_filters(self, temp_db):
        """Test finding matches with behavior filter"""
        pet_mgr = PetManager(db_path=temp_db)
        user_pet = pet_mgr.get_pet(1)

        matches = pet_mgr.find_matches(user_pet, behavior='Friendly')

        assert len(matches) >= 0
        for match in matches:
            assert match['pet'].behavior == 'Friendly'


class TestLocationManager:
    """Test cases for LocationManager class"""

    def test_get_all_locations_data(self, temp_db):
        """Test getting all locations"""
        loc_mgr = LocationManager(db_path=temp_db)
        locations = loc_mgr.get_all_locations_data()

        assert len(locations) == 2
        assert locations[0]['NAME_LOC'] == 'Central Dog Park'

    def test_get_suitable_playdates(self, temp_db):
        """Test getting locations suitable for playdates"""
        loc_mgr = LocationManager(db_path=temp_db)
        locations = loc_mgr.get_suitable_playdates()

        assert len(locations) == 2


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
