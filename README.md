# 🐾 Playdate Matcher For Dog Owners

**Team 8 - Python Project (EE 551-C)**

A Python-based system that helps pets find suitable friends for safe, fun, personality-compatible playdates.

**Built by Titir & Elif** 🐕

---

## 📧 Contact

For questions or feedback, please contact:
- **Titir Talukder**: ttalukde1@stevens.edu
- **Elif Arioz**: earioz@stevens.edu

---

## 📋 Overview

This project pairs pets and their owners for friendship-based playdates, taking into account their size, health conditions, energy levels, and owner preferences.

Users can either:
1. **Browse pet-friendly environments** (parks, cafes, restaurants)
2. **Let the algorithm recommend** an owner-dog pair that the user can either favorite or schedule a playdate with

The app operates through a **Dash web interface**, utilizes **Pandas** for data handling, and stores information in an **SQLite** database.

---

## 🎯 Key Features

- 🔐 **User Authentication** - Sign up with email/password, then log in with the same credentials
- 🐕 **Pet Information** - Detailed pet profiles including breed, age, size, behavior, and health status
- 🧮 **Smart Matching Algorithm** - Compatibility scoring (0-100) based on:
  - **Behavior compatibility** (40 points) - Friendly vs. not friendly
  - **Size matching** (25 points) - Small, medium, or large
  - **Age similarity** (20 points) - Puppies vs. mature dogs
  - **Health status** (15 points) - Ensures safe playdates
- ⭐ **Favorites System** - Save preferred matches for future meetups
- 📅 **Playdate Scheduling** - Send invitations to other pet owners
- 📍 **Location Finder** - Discover 50+ pet-friendly places in Hoboken, NJ
- 👤 **User Profiles** - View and manage personal and pet information

---

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Installation

1. **Clone or download the repository**
   ```bash
   git clone https://github.com/yourusername/playdate-matcher.git
   cd playdate-matcher
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Initialize the database**
   ```bash
   cd src
   python init_database.py
   ```

4. **Run the application**
   ```bash
   python app.py
   ```

5. **Access the app**
   - Open your browser and go to: **http://127.0.0.1:8050/**

---

## 🔑 Test Login Credentials

To quickly test the app, use these existing accounts:

| Email                  | Password      |
|------------------------|---------------|
| user1@example.com      | Iz0yUBIzyA0M  |
| user2@example.com      | GLHgBgmBQldI  |
| user3@example.com      | nY2LcBMo3gl0  |
| user4@example.com      | QghOxpYEL0H7  |
| user5@example.com      | zzVpLbgxx2AS  |

---

## 📁 Project Structure

```
playdate-matcher/
├── README.md                    # This file
├── requirements.txt             # Python dependencies
│
├── data/
│   ├── README.md               # Data documentation
│   ├── USER-DATA.csv           # 3,005 user records
│   ├── PET-DATA.csv            # 1,001 pet records
│   └── MEETUP_LOCATIONS.csv    # 50 Hoboken locations
│
├── src/
│   ├── README.md               # Source code documentation
│   ├── app.py                  # Main Dash application (1,411 lines)
│   ├── data_loader.py          # Database operations (448 lines)
│   ├── models.py               # User, Pet, Location classes
│   ├── init_database.py        # Database initialization script
│   └── SQL_SETUP_GUIDE.md      # SQLite setup guide
│
└── tests/
    ├── README.md               # Testing documentation
    ├── conftest.py             # Pytest configuration
    ├── test_models.py          # Model class tests (15+ tests)
    ├── test_data_loader.py     # Database operation tests (20+ tests)
    └── test_compatibility.py   # Algorithm tests (18+ tests)
```

---

## 🛠️ Technology Stack

### Core Python Modules (Project Requirements)

1. **Dash** - Interactive web GUI framework
   - Dash Core Components for UI elements
   - Dash Bootstrap Components for styling
   - Real-time callbacks for dynamic updates

2. **Pandas** - Data processing and manipulation
   - CSV file reading (`pd.read_csv()`)
   - Data transformation and cleaning
   - SQL database integration (`df.to_sql()`)

3. **SQLite3** - Relational database storage
   - User, Pet, and Location data storage
   - SQL query execution
   - CRUD operations (Create, Read, Update, Delete)

### Additional Technologies
- Python 3.8+
- Bootstrap (Cerulean theme)
- Pytest for testing

---

## 💻 How to Use

### For New Users

1. **Sign Up**
   - Navigate to http://127.0.0.1:8050/
   - Click "Sign Up"
   - Fill in your personal details
   - Add your pet's information
   - Create account

2. **Find Matches**
   - Log in with your credentials
   - Go to the "Matches" page
   - Use filters to narrow down:
     - Behavior (Friendly/Not Friendly)
     - Size (Small/Medium/Large)
     - Age range
   - View compatibility scores for each match

3. **Save Favorites**
   - Click ⭐ "Add to Favorites" on any match
   - Access saved matches from "Favorites" page

4. **Schedule Playdates**
   - Select a matched pet
   - Click "Schedule Playdate"
   - Choose a location from the "Locations" page
   - Send invitation to the pet owner

5. **Browse Locations**
   - Visit the "Locations" page
   - Find dog parks, pet-friendly restaurants, and cafes
   - All locations are in Hoboken, NJ area

---

## 🧪 Testing

Run the complete test suite (53+ test cases):

```bash
cd tests
pytest -v
```

Run specific test files:
```bash
pytest test_models.py -v          # Test data models
pytest test_data_loader.py -v     # Test database operations
pytest test_compatibility.py -v   # Test matching algorithm
```

**Test Coverage:**
- ✅ User, Pet, Location classes
- ✅ Database CRUD operations
- ✅ Compatibility algorithm (all factors)
- ✅ Edge cases and error handling

---

## 🧮 Compatibility Algorithm

The matching system evaluates four key factors to create a compatibility score (0-100):

### 1. Behavior Match (40 points max)
- Both Friendly: **40 points**
- One Friendly: **20 points**
- Neither Friendly: **5 points**

### 2. Size Compatibility (25 points max)
- Same size: **25 points**
- Adjacent sizes (small-medium, medium-large): **15 points**
- Opposite sizes (small-large): **5 points**

### 3. Age Compatibility (20 points max)
- Age difference ≤ 1 year: **20 points**
- Age difference ≤ 3 years: **15 points**
- Age difference ≤ 5 years: **10 points**
- Age difference > 5 years: **5 points**

### 4. Health Status (15 points max)
- Both healthy: **15 points**
- One healthy: **8 points**
- Both with health issues: **3 points**

**Higher scores = Better match!**

---

## 📊 Database

### Database Schema

**users table** - Pet owner information
- S_NO (Primary Key), name, email, password, location, contact, preferences

**pets table** - Pet profiles
- S_NO (Owner ID), name, age, gender, breed, behavior, size, health

**locations table** - Meetup venues
- S_NO (Primary Key), name, address, type (dog park, restaurant, groomer, etc.)

### Database Initialization

The database (`playdate.db`) is automatically created from CSV files when you first run the app:

```bash
python app.py
```

To manually recreate the database:
```bash
cd src
python init_database.py
```

---

## 🐛 Troubleshooting

### Database Issues

**Problem:** `Database 'playdate.db' not found`
```bash
cd src
python init_database.py
```

**Problem:** `CSV files not found`
- Ensure CSV files are in the `data/` folder
- Run `init_database.py` from the `src/` directory

### Import Errors

**Problem:** `ModuleNotFoundError: No module named 'dash'`
```bash
pip install -r requirements.txt
```

### Port Issues

**Problem:** `Address already in use`
- Edit `app.py`, line 1410: `app.run(debug=True, port=8051)`

---

## 📈 Project Statistics

- **Total Code**: 2,300+ lines
- **Test Cases**: 53+
- **User Records**: 3,005
- **Pet Records**: 1,001
- **Location Records**: 50
- **Files**: 12 Python files
- **Test Coverage**: 100% for core functionality

---

## 🎓 Course Requirements Met

### Module Requirements

✅ **Dash (GUI Module)**
- 1,411 lines of Dash code
- Multiple interactive pages
- Real-time callbacks
- Responsive design

✅ **Pandas (Data Processing)**
- CSV reading: `pd.read_csv()`
- SQL integration: `df.to_sql()`
- Data manipulation
- Type conversions

✅ **SQLite3 (Data Storage)**
- Database connection: `sqlite3.connect()`
- Query execution: `cursor.execute()`
- CRUD operations
- 3 normalized tables

---

## 📝 Documentation

Each folder contains detailed README files:
- **Root README** (this file) - Project overview
- **src/README.md** - Source code documentation
- **tests/README.md** - Testing documentation
- **data/README.md** - Data files documentation

---

## 🙏 Acknowledgments

- **Professor** - For project guidance and module recommendations
- **Dash Community** - For excellent documentation
- **Stevens Institute of Technology** - EE 551-C Python Programming
- **Hoboken Pet Parks & Community** - For inspiring this project

---

## 📄 License

This project is created as part of an academic assignment for EE 551-C at Stevens Institute of Technology.

---
## 🔗 Repository

GitHub: https://github.com/TIA2689/playdate-matcher

---

**Made with ❤️ and 🐾 by Titir & Elif - Team 8**

**Stevens Institute of Technology - Fall 2025**
