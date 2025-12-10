"""
Test suite for models.py
Tests User, Pet, and Location classes
"""
import pytest
import sys
import os

# Add src to path so we can import models
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from models import User, Pet, Location


class TestUser:
    """Test cases for User class"""

    def test_user_creation(self):
        """Test creating a User object"""
        user_data = {
            'S_NO': 1,
            'USER_FIRST_NAME': 'John',
            'USER_LAST_NAME': 'Doe',
            'email': 'john@example.com',
            'USER_LOCATION': 'Downtown',
            'USER_CONTACT': '1234567890',
            'HIDE_MY_NAME': 'No'
        }
        user = User(user_data)

        assert user.s_no == 1
        assert user.first_name == 'John'
        assert user.last_name == 'Doe'
        assert user.email == 'john@example.com'
        assert user.location == 'Downtown'

    def test_get_display_name_visible(self):
        """Test display name when user doesn't hide name"""
        user_data = {
            'S_NO': 1,
            'USER_FIRST_NAME': 'John',
            'USER_LAST_NAME': 'Doe',
            'HIDE_MY_NAME': 'No'
        }
        user = User(user_data)

        assert user.get_display_name() == 'John Doe'

    def test_get_display_name_hidden(self):
        """Test display name when user hides name"""
        user_data = {
            'S_NO': 1,
            'USER_FIRST_NAME': 'John',
            'USER_LAST_NAME': 'Doe',
            'HIDE_MY_NAME': 'Yes'
        }
        user = User(user_data)

        assert user.get_display_name() == 'John D.'

    def test_get_display_name_hidden_numeric(self):
        """Test display name when hide name is numeric (1)"""
        user_data = {
            'S_NO': 1,
            'USER_FIRST_NAME': 'Jane',
            'USER_LAST_NAME': 'Smith',
            'HIDE_MY_NAME': 1
        }
        user = User(user_data)

        assert user.get_display_name() == 'Jane S.'

    def test_to_dict(self):
        """Test converting User to dictionary"""
        user_data = {
            'S_NO': 1,
            'USER_FIRST_NAME': 'John',
            'USER_LAST_NAME': 'Doe',
            'USER_LOCATION': 'Downtown'
        }
        user = User(user_data)
        user_dict = user.to_dict()

        assert user_dict['S_NO'] == 1
        assert user_dict['USER_FIRST_NAME'] == 'John'
        assert user_dict['USER_LAST_NAME'] == 'Doe'
        assert user_dict['USER_LOCATION'] == 'Downtown'


class TestPet:
    """Test cases for Pet class"""

    def test_pet_creation(self):
        """Test creating a Pet object"""
        pet_data = {
            'S_NO': 1,
            'PET_NAME': 'Buddy',
            'PET_AGE': 3.5,
            'PET_GENDER': 'Male',
            'PET_BREED': 'Golden Retriever',
            'PET_COLOR': 'Golden',
            'PET_BEHAVIOUR': 'Friendly',
            'PET_SIZE': 'large',
            'PET_HEALTH': 'yes'
        }
        pet = Pet(pet_data)

        assert pet.s_no == 1
        assert pet.name == 'Buddy'
        assert pet.age == 3.5
        assert pet.breed == 'Golden Retriever'
        assert pet.behavior == 'Friendly'
        assert pet.size == 'large'

    def test_compatibility_perfect_match(self):
        """Test compatibility score for perfect match"""
        pet1_data = {
            'S_NO': 1,
            'PET_NAME': 'Buddy',
            'PET_AGE': 3.0,
            'PET_BEHAVIOUR': 'Friendly',
            'PET_SIZE': 'medium',
            'PET_HEALTH': 'yes'
        }
        pet2_data = {
            'S_NO': 2,
            'PET_NAME': 'Max',
            'PET_AGE': 3.0,
            'PET_BEHAVIOUR': 'Friendly',
            'PET_SIZE': 'medium',
            'PET_HEALTH': 'yes'
        }

        pet1 = Pet(pet1_data)
        pet2 = Pet(pet2_data)

        score = pet1.calculate_compatibility(pet2)

        # Perfect match: 40 (behavior) + 25 (size) + 20 (age) + 15 (health) = 100
        assert score == 100

    def test_compatibility_different_behavior(self):
        """Test compatibility with different behaviors"""
        pet1_data = {
            'S_NO': 1,
            'PET_BEHAVIOUR': 'Friendly',
            'PET_SIZE': 'medium',
            'PET_AGE': 3.0,
            'PET_HEALTH': 'yes'
        }
        pet2_data = {
            'S_NO': 2,
            'PET_BEHAVIOUR': 'Not Friendly',
            'PET_SIZE': 'medium',
            'PET_AGE': 3.0,
            'PET_HEALTH': 'yes'
        }

        pet1 = Pet(pet1_data)
        pet2 = Pet(pet2_data)

        score = pet1.calculate_compatibility(pet2)

        # One friendly: 20 (behavior) + 25 (size) + 20 (age) + 15 (health) = 80
        assert score == 80

    def test_compatibility_different_sizes(self):
        """Test compatibility with different sizes"""
        pet1_data = {
            'S_NO': 1,
            'PET_BEHAVIOUR': 'Friendly',
            'PET_SIZE': 'small',
            'PET_AGE': 3.0,
            'PET_HEALTH': 'yes'
        }
        pet2_data = {
            'S_NO': 2,
            'PET_BEHAVIOUR': 'Friendly',
            'PET_SIZE': 'large',
            'PET_AGE': 3.0,
            'PET_HEALTH': 'yes'
        }

        pet1 = Pet(pet1_data)
        pet2 = Pet(pet2_data)

        score = pet1.calculate_compatibility(pet2)

        # Size diff of 2: 40 (behavior) + 5 (size) + 20 (age) + 15 (health) = 80
        assert score == 80

    def test_compatibility_different_ages(self):
        """Test compatibility with significant age difference"""
        pet1_data = {
            'S_NO': 1,
            'PET_BEHAVIOUR': 'Friendly',
            'PET_SIZE': 'medium',
            'PET_AGE': 2.0,
            'PET_HEALTH': 'yes'
        }
        pet2_data = {
            'S_NO': 2,
            'PET_BEHAVIOUR': 'Friendly',
            'PET_SIZE': 'medium',
            'PET_AGE': 10.0,
            'PET_HEALTH': 'yes'
        }

        pet1 = Pet(pet1_data)
        pet2 = Pet(pet2_data)

        score = pet1.calculate_compatibility(pet2)

        # Age diff > 5: 40 (behavior) + 25 (size) + 5 (age) + 15 (health) = 85
        assert score == 85

    def test_to_dict(self):
        """Test converting Pet to dictionary"""
        pet_data = {
            'S_NO': 1,
            'PET_NAME': 'Buddy',
            'PET_AGE': 3.5,
            'PET_SIZE': 'large',
            'PET_BEHAVIOUR': 'Friendly',
            'PET_BREED': 'Golden Retriever'
        }
        pet = Pet(pet_data)
        pet_dict = pet.to_dict()

        assert pet_dict['S_NO'] == 1
        assert pet_dict['PET_NAME'] == 'Buddy'
        assert pet_dict['PET_AGE'] == 3.5


class TestLocation:
    """Test cases for Location class"""

    def test_location_creation(self):
        """Test creating a Location object"""
        location_data = {
            'S_NO': 1,
            'NAME_LOC': 'Hoboken Dog Park',
            'ADDRESS': '123 Park Ave',
            'DOG_PARK': 1,
            'RESTAURANT': 0,
            'GROOMER': 0
        }
        location = Location(location_data)

        assert location.s_no == 1
        assert location.name == 'Hoboken Dog Park'
        assert location.address == '123 Park Ave'
        assert location.is_dog_park == True
        assert location.is_restaurant == False

    def test_is_suitable_for_playdate_dog_park(self):
        """Test if dog park is suitable for playdate"""
        location_data = {
            'S_NO': 1,
            'NAME_LOC': 'Dog Park',
            'DOG_PARK': 1,
            'RESTAURANT': 0
        }
        location = Location(location_data)

        assert location.is_suitable_for_playdate() == True

    def test_is_suitable_for_playdate_restaurant(self):
        """Test if restaurant is suitable for playdate"""
        location_data = {
            'S_NO': 2,
            'NAME_LOC': 'Pet Cafe',
            'DOG_PARK': 0,
            'RESTAURANT': 1
        }
        location = Location(location_data)

        assert location.is_suitable_for_playdate() == True

    def test_is_suitable_for_playdate_groomer(self):
        """Test if groomer is NOT suitable for playdate"""
        location_data = {
            'S_NO': 3,
            'NAME_LOC': 'Pet Groomer',
            'DOG_PARK': 0,
            'RESTAURANT': 0,
            'GROOMER': 1
        }
        location = Location(location_data)

        assert location.is_suitable_for_playdate() == False

    def test_to_dict(self):
        """Test converting Location to dictionary"""
        location_data = {
            'S_NO': 1,
            'NAME_LOC': 'Dog Park',
            'ADDRESS': '123 Park Ave',
            'DOG_PARK': 1
        }
        location = Location(location_data)
        loc_dict = location.to_dict()

        assert loc_dict['S_NO'] == 1
        assert loc_dict['NAME_LOC'] == 'Dog Park'
        assert loc_dict['DOG_PARK'] == 1


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
