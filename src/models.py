# Data models: User/Pet classes used across data_loader and match_algorithm.

import dash
from dash import dcc, html, Input, Output, State, callback_context
import dash_bootstrap_components as dbc
import pandas as pd
import sqlite3
from typing import Optional, List, Dict, Any
from datetime import datetime, date
import functools
import os
import sys

#  Step 0. CONFIGURATION & DATABASE SETUP 

# Defining the database file name
DB_NAME = 'pawsome_playdates.db'

# Step 1. CORE MODEL CLASSES
# The model classes remain the same, instantiated from DB dictionary results.

class User:
    """Represents a single user in the system."""
  
    def __init__(self, user_data: Dict):
        self.s_no = user_data.get('S_NO')
        self.first_name = user_data.get('USER_FIRST_NAME', '')
        self.last_name = user_data.get('USER_LAST_NAME', '')
        self.location = user_data.get('USER_LOCATION', '')
        self.contact = user_data.get('USER_CONTACT', '')
        self.hide_name = user_data.get('HIDE_MY_NAME', 'No') # 'No' or 0, 'Yes' or 1

    def get_display_name(self) -> str:
        """Get display name (respects privacy setting)."""
        full_name = f"{self.first_name} {self.last_name}"
        if self.hide_name in ('Yes', 1):
            return f"{self.first_name} {self.last_name[0]}."
        return full_name

    def to_dict(self) -> Dict:
        return {'S_NO': self.s_no, 'USER_FIRST_NAME': self.first_name, 'USER_LAST_NAME': self.last_name, 'USER_LOCATION': self.location}

class Pet:
    """Represents a single pet in the system."""
    def __init__(self, pet_data: Dict):
        self.s_no = pet_data.get('S_NO') # Owner ID
        self.name = pet_data.get('PET_NAME', '')
        self.age = pet_data.get('PET_AGE', 0)
        self.gender = pet_data.get('PET_GENDER', '')
        self.breed = pet_data.get('PET_BREED', 'Unknown Mix')
        self.color = pet_data.get('PET_COLOR', '')
        self.behavior = pet_data.get('PET_BEHAVIOUR', 'Friendly')
        self.size = pet_data.get('PET_SIZE', 'medium')
        self.health = pet_data.get('PET_HEALTH', 'no')

   # def calculate_compatibility(self, other_pet: 'Pet') -> int:
    #    """Calculate compatibility score with another pet. Returns score from 0-100."""
     #   score = 0
      #  if self.behavior == other_pet.behavior: score += 40
      #  if self.size.lower() == other_pet.size.lower(): score += 25
      #  age_diff = abs(self.age - other_pet.age)
      #  if age_diff <= 3: score += 20
      #  elif age_diff <= 5: score += 10
      #  if self.health == 'no' and other_pet.health == 'no': score += 10
      #  if self.gender.lower() != other_pet.gender.lower(): score += 5
      #  else: score += 3
      #  return min(score, 100)
    
    def to_dict(self) -> Dict:
        return {'S_NO': self.s_no, 'PET_NAME': self.name, 'PET_AGE': self.age, 'PET_SIZE': self.size, 'PET_BEHAVIOUR': self.behavior, 'PET_BREED': self.breed}

class Location:
    """Represents a pet-friendly location."""
  
    def __init__(self, location_data: Dict):
        self.s_no = location_data.get('S_NO')
        self.name = location_data.get('NAME_LOC', '')
        self.address = location_data.get('ADDRESS', '')
        # Convert 1/0 from DB to boolean
        self.is_dog_park = bool(location_data.get('DOG_PARK', 0))
        self.is_restaurant = bool(location_data.get('RESTAURANT', 0))
        self.is_groomer = bool(location_data.get('GROOMER', 0))
        
    def is_suitable_for_playdate(self) -> bool:
        return self.is_dog_park or self.is_restaurant # Simplified for brevity

    def to_dict(self) -> Dict:
        return {'S_NO': self.s_no, 'NAME_LOC': self.name, 'ADDRESS': self.address, 'DOG_PARK': int(self.is_dog_park)}









