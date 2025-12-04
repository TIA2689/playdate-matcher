
from typing import List, Dict, Optional
from models import User, Pet, Location
import sqlite3
import os
import pandas as pd


DB_NAME = "playdate.db"

class DatabaseManager:
    """This class made for all database interactions."""

    def __init__(self, db_name: str = DB_NAME):
        self.db_name = db_name

    def _execute_query(self, query: str, params: Optional[tuple] = None, fetch_one: bool = False) -> Optional[
        List[Dict]]:
        """connects, runs a query, and returns a list of dictionaries with the results."""
        conn = None
        try:
            conn = sqlite3.connect(self.db_name)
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


# creating a class for to manager class (DB-BASED)

class UserManager(DatabaseManager):
    """"connects, runs a query, and outputs the results as a dictionary list. """

    def get_user(self, user_id: int) -> Optional[User]:
        query = "SELECT * FROM users WHERE S_NO = ?"
        result = self._execute_query(query, (user_id,), fetch_one=True)
        return User(result[0]) if result else None

    def get_all_users_data(self) -> List[Dict]:
        query = "SELECT * FROM users"
        return self._execute_query(query) or []

    def get_user_by_email(self, email: str) -> Optional[User]:
        """Get user by email address"""
        query = "SELECT * FROM users WHERE USER_EMAIL = ?"
        result = self._execute_query(query, (email,), fetch_one=True)
        return User(result[0]) if result else None


class PetManager(DatabaseManager):
    def get_pet(self, pet_id: int) -> Optional[Pet]:
        query = "SELECT * FROM pets WHERE S_NO = ?"
        result = self._execute_query(query, (pet_id,), fetch_one=True)
        return Pet(result[0]) if result else None

    def get_all_pets(self) -> List[Pet]:
        query = "SELECT * FROM pets"
        results = self._execute_query(query)
        return [Pet(data) for data in results] if results else []

    def get_all_pets_data(self) -> List[Dict]:
        """returns unprocessed dictionaries for use in statistics and charts."""
        query = "SELECT * FROM pets"
        return self._execute_query(query) or []

    def get_user_pet(self, user_id: int) -> Optional[Pet]:
        """Obtain a particular user's pet (S_NO)."""
        query = "SELECT * FROM pets WHERE S_NO = ?"
        result = self._execute_query(query, (user_id,), fetch_one=True)
        return Pet(result[0]) if result else None

    def find_matches(self, user_pet: Pet, behavior: str = None, size: str = None, age_min: float = None,
                     age_max: float = None) -> List[Dict]:
        """Use SQL filters to find compatible pets, followed by a compatibility score."""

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
            matches.append({
                'pet': other_pet,
                'score': score
            })

        matches.sort(key=lambda x: x['score'], reverse=True)
        return matches


class LocationManager(DatabaseManager):
    def get_all_locations_data(self) -> List[Dict]:
        """Obtain a particular user's pet (S_NO)."""
        query = "SELECT * FROM locations"
        return self._execute_query(query) or []

    def get_suitable_playdates(self) -> List[Location]:
        query = "SELECT * FROM locations WHERE DOG_PARK = 1 OR WALKING_PATH = 1"  # Simplified
        results = self._execute_query(query)
        return [Location(data) for data in results] if results else []


def initialize_database_and_managers():
    """creates managers and, if CSVs are missing, initializes the database."""

    import os


    base_dir = os.path.dirname(os.path.abspath(__file__))
    csv_user = os.path.join(base_dir, '..', 'data', 'USER-DATA.csv')
    csv_pet = os.path.join(base_dir, '..', 'data', 'PET-DATA.csv')
    csv_loc = os.path.join(base_dir, '..', 'data', 'MEETUP_LOCATIONS.csv')

    if not os.path.exists(DB_NAME):
        print(f"🔴 WARNING: Database '{DB_NAME}' not found. Creating from CSVs...")

def initialize_database_and_managers():
    """creates managers and, if CSVs are missing, initializes the database."""


    if not os.path.exists(DB_NAME):

        print(f"🔴 WARNING: Database '{DB_NAME}' not found. Please run the previous SQLite script to create it.")

        try:
            conn = sqlite3.connect(DB_NAME)

            users_df = pd.read_csv(csv_user)
            pets_df = pd.read_csv(csv_pet)
            locations_df = pd.read_csv(csv_loc)

            users_df.to_sql('users', conn, if_exists='replace', index=False)
            pets_df.to_sql('pets', conn, if_exists='replace', index=False)
            locations_df.to_sql('locations', conn, if_exists='replace', index=False)

            conn.close()
            print("✅ Database created successfully from CSVs!")
        except Exception as e:
            print(f"❌ Error creating database: {e}")


    global USER_MGR, PET_MGR, LOC_MGR
    USER_MGR = UserManager()
    PET_MGR = PetManager()
    LOC_MGR = LocationManager()
    print("✅ Managers initialized for Dash use.")


initialize_database_and_managers()

