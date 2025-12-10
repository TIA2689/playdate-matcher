
# 🐾 Pawsome Playdates: Source Code Overview

This documentation details the core components and architecture within the `src/` directory of the Pawsome Playdates application.

## 📂 `src/` Directory Breakdown

This directory contains all the source code for the interactive pet matching application.

| File | Primary Responsibility | Lines of Code | Key Concepts |
| :--- | :--- | :--- | :--- |
| `app.py` | **Main Dash Application** | \~1,411 | User Interface (UI), Page Layouts, Callbacks, Routing. |
| `models.py` | **Data Model Classes** | \~300+ | `User`, `Pet`, `Location` definitions, **Compatibility Scoring Logic**. |
| `data_loader.py` | **Database Management** | \~448 | SQLite Bridge, Auto-initialization from CSVs, CRUD operations. |
| `init_database.py` | **Setup Script** | N/A | Standalone script for creating and verifying the `playdate.db`. |

-----

## 💻 `app.py`: The Main Application

`app.py` is the heart of the project, creating and running the interactive web interface using Dash.

### 1\. Page Layouts

This file defines the layout functions for all user views:

  * `login_layout()` / `signup_layout()`: User authentication.
  * `home_layout()`: Main dashboard after login.
  * `matches_layout()`: Browsing and filtering potential matches.
  * `favorites_layout()` / `playdates_layout()`: Managing saved matches and scheduled meetups.
  * `locations_layout()`: Interactive map of meetup spots.
  * `profile_layout()`: User and pet information management.

### 2\. Callback Functions

Multiple `@app.callback` decorators manage all user interactions, including:

  * User authentication (login/logout).
  * Navigation between pages using `dcc.Location`.
  * Match filtering (behavior, size, age).
  * Adding/removing favorites and scheduling playdates.
  * Profile updates.

### 3\. Running and Configuration

```bash
python app.py
# Visit http://127.0.0.1:8050/
```

**Configuration Notes:**

  * **Theme:** Change the Bootstrap theme at **Line 36** (e.g., `external_stylesheets=[dbc.themes.CERULEAN]`).
  * **Port:** Change the port at **Line 1410** (e.g., `app.run(debug=True, port=8050)`).

-----

## 📊 `models.py`: Data Models and Core Logic

This file defines the structure and behavior of the application's core data objects.

### Classes Defined

| Class | Purpose | Key Feature |
| :--- | :--- | :--- |
| `User(user_data: Dict)` | Represents a pet owner. | Handles the privacy feature (`get_display_name()`). |
| `Pet(pet_data: Dict)` | Represents a pet. | **Core Feature:** `calculate_compatibility(other_pet)` method. |
| `Location(location_data: Dict)` | Represents a meetup location. | `is_suitable_for_playdate()` validation. |

### Compatibility Algorithm

The `Pet.calculate_compatibility` method returns a score (0-100) based on weighted factors:

| Factor | Weight (Points) | Scoring Details |
| :--- | :--- | :--- |
| **Behavior** | 40 | Friendly/Friendly $\rightarrow 40$; One Friendly $\rightarrow 20$; Else $\rightarrow 5$. |
| **Size** | 25 | Same Size $\rightarrow 25$; Adjacent Size $\rightarrow 15$; Different $\rightarrow 5$. |
| **Age** | 20 | $\le 1$ yr difference $\rightarrow 20$; $\le 3$ yrs difference $\rightarrow 15$; etc. |
| **Health** | 15 | Both Healthy $\rightarrow 15$; One Healthy $\rightarrow 8$; Else $\rightarrow 3$. |

-----

## 🗄️ `data_loader.py`: Database Management

This module handles all interactions with the SQLite database (`playdate.db`), including automatic initialization from CSV files.

### Manager Classes

All managers inherit from `DatabaseManager`, which ensures the database exists and initializes it from CSVs if it doesn't.

  * `UserManager()`: Manages user creation, fetching user data by ID or email (for login).
  * `PetManager()`: Manages pet data, including the critical `find_matches()` function.
  * `LocationManager()`: Manages location data, fetching all locations or filtering for suitable playdate venues.

### Database Connection Flow

1.  Import `data_loader` module.
2.  Create a Manager (e.g., `PetManager()`).
3.  `DatabaseManager.__init__()` checks for `playdate.db`.
4.  If missing, it runs `_initialize_database_from_csvs()`, loading `USER-DATA.csv`, `PET-DATA.csv`, and `MEETUP_LOCATIONS.csv` into their respective tables.
5.  Database is ready for queries.

-----

## 🛠️ `init_database.py`: Setup and Verification

This is a standalone script used for initial setup, database reset, and verification.

**Usage:**

```bash
cd src
python init_database.py
```

**Output Example:**

```
...
✅ Connected to database: playdate.db
📊 Loading USER-DATA.csv...
✅ Created table 'users' with 3005 rows
📊 Loading PET-DATA.csv...
✅ Created table 'pets' with 1001 rows
🎉 Database initialization complete!
```

-----

## 🔗 Module Interactions

### Data Flow Diagram

This shows the interaction between the application's main components during a request (e.g., finding matches):

### Example: Finding Matches

```python
# In app.py callback:
def update_matches(behavior_filter, ...):
    # 1. Get user's pet model object
    user_pet = PET_MGR.get_user_pet(current_user_id)
    
    # 2. Find matches (uses data_loader to query DB)
    matches = PET_MGR.find_matches(user_pet=user_pet, filters=...)
    
    # 3. Matches are returned as a list of Pet objects and compatibility scores (calculated in models.py)
    # matches = [{'pet': Pet_object, 'score': 85}, ...]
    
    # 4. Create UI cards (in app.py)
    return create_match_cards(matches)
```

-----

## 🐛 Common Issues & Solutions

| Issue | Problem Description | Solution |
| :--- | :--- | :--- |
| **Import Errors** | `ModuleNotFoundError: No module named 'models'` | Ensure you're running the scripts (`python app.py` or `python init_database.py`) from **inside** the `src/` directory. |
| **Database Path** | CSV files are not found during setup. | `init_database.py` expects the CSVs in the same directory (`src/`). |
| **Port Conflicts** | Port 8050 already in use. | Change the port number in `app.py` (near Line 1410). |

-----

## 📝 Code Style & Quality

  * **Standard:** PEP 8 compliant.
  * **Readability:** Type hints in function signatures and docstrings for classes/methods are used throughout.
  * **Clarity:** Comments for complex logic (e.g., scoring) and descriptive variable names.
  * **Security:** Parameterized queries are used in `data_loader.py` for SQLite operations.

-----
