# 📊 Data Directory (`data/`)

This directory contains all the CSV data files used to populate the Pawsome Playdates database.

---

## 📁 Files Overview

### `USER-DATA.csv`
**User/Pet Owner Information**

#### Statistics
- **Total Records**: 3,005 users
- **File Size**: ~1.2 MB
- **Encoding**: UTF-8

#### Schema

| Column Name       | Type    | Description                          | Example              |
|-------------------|---------|--------------------------------------|----------------------|
| S_NO              | Integer | Unique user ID (Primary Key)        | 1, 2, 3, ...        |
| USER_FIRST_NAME   | String  | User's first name                    | "Scott", "Jane"     |
| USER_LAST_NAME    | String  | User's last name                     | "Sheppard", "Smith" |
| email             | String  | User's email (login credential)      | user1@example.com   |
| password          | String  | User's password                      | Iz0yUBIzyA0M        |
| USER_DOB          | String  | Date of birth (DD-MM-YYYY)          | "31-08-1992"        |
| USER_GENDER       | String  | Gender (Male/Female/Other)           | "Male"              |
| USER_LOCATION     | String  | City/area of residence               | "Hollandfort"       |
| USER_CONTACT      | String  | Phone number                         | "421-429-7655"      |
| USER_EDU          | String  | Education level                      | "High School"       |
| USER_DIET         | String  | Dietary preference                   | "Vegan", "Non-Veg"  |
| NO_OF_PETS        | Integer | Number of pets owned                 | 1, 2, 3, ...        |
| FIRST_TIME_OWNER  | String  | First-time pet owner? (Yes/No)       | "Yes", "No"         |
| INTRO_ESSAY_1     | String  | User introduction text               | "Hi my name is..."  |
| HIDE_MY_NAME      | String  | Privacy setting (Yes/No)             | "Yes", "No"         |

#### Sample Data
```csv
S_NO,USER_FIRST_NAME,USER_LAST_NAME,email,password,USER_LOCATION,HIDE_MY_NAME
1,Scott,Sheppard,user1@example.com,Iz0yUBIzyA0M,Hollandfort,Yes
2,Stanley,Lewis,user2@example.com,GLHgBgmBQldI,Port Margaretfurt,No
3,Javier,Li,user3@example.com,nY2LcBMo3gl0,Dianaland,Yes
```

#### Data Quality
- ✅ No duplicate email addresses
- ✅ All required fields populated
- ⚠️  Some phone numbers have formatting issues (# symbols)
- ✅ Privacy flags properly set

#### Usage
```python
import pandas as pd

# Load user data
df = pd.read_csv('USER-DATA.csv')
print(f"Total users: {len(df)}")

# Filter by location
hoboken_users = df[df['USER_LOCATION'].str.contains('Hoboken', na=False)]
```

---

### `PET-DATA.csv`
**Pet Information**

#### Statistics
- **Total Records**: 1,001 pets
- **File Size**: ~150 KB
- **Encoding**: UTF-8

#### Schema

| Column Name      | Type    | Description                          | Example                    |
|------------------|---------|--------------------------------------|----------------------------|
| S_NO             | Integer | Owner's user ID (Foreign Key)        | 1, 2, 3, ...              |
| PET_NAME         | String  | Pet's name                           | "Rosie", "Bella", "Max"   |
| PET_AGE          | Float   | Pet's age in years                   | 0.17, 3.5, 8.0            |
| PET_GENDER       | String  | Pet's gender (Male/Female)           | "Male", "Female"          |
| PET_BREED        | String  | Dog breed                            | "Beagle", "Unknown Mix"   |
| PET_COLOR        | String  | Primary coat color                   | "brown", "black", "white" |
| PET_BEHAVIOUR    | String  | Temperament (Friendly/Not Friendly)  | "Friendly"                |
| PET_SIZE         | String  | Size category (small/medium/large)   | "small", "medium"         |
| PET_HEALTH       | String  | Health status (yes/no for issues)    | "yes", "no"               |
| FUR_LENGTH       | String  | Coat length (short/medium/long)      | "short", "long"           |
| PET_DESCRIPTION  | String  | Detailed pet description             | "Ruby is an 8-year-old..." |

#### Sample Data
```csv
S_NO,PET_NAME,PET_AGE,PET_GENDER,PET_BREED,PET_BEHAVIOUR,PET_SIZE,PET_HEALTH
1,ROSIE,8.0,Female,Beagle,Friendly,small,no
2,BELLA,0.17,Female,Unknown Mix,Friendly,small,no
3,LUNA,6.0,Female,Shih Tzu,Friendly,medium,no
4,MAX,3.5,Male,German Shepherd,Friendly,medium,no
5,BUDDY,2.0,Male,Labrador,Friendly,large,yes
```

#### Data Statistics

**Age Distribution:**
- Minimum: 0.15 years (2 months)
- Maximum: 13.08 years
- Average: 2.79 years
- Median: 1.58 years

**Size Distribution:**
- Small: ~33%
- Medium: ~40%
- Large: ~27%

**Behavior Distribution:**
- Friendly: ~85%
- Not Friendly: ~15%

**Health Status:**
- Healthy (yes): ~70%
- Health Issues (no): ~30%

#### Data Quality
- ✅ All pets have names
- ✅ Age range realistic (0.15 - 13 years)
- ✅ Valid size categories
- ✅ Behavior flags properly set
- ✅ Breed information provided (or "Unknown Mix")

#### Usage
```python
import pandas as pd

# Load pet data
df = pd.read_csv('PET-DATA.csv')

# Statistics
print(f"Total pets: {len(df)}")
print(f"Average age: {df['PET_AGE'].mean():.2f} years")

# Filter friendly large dogs
friendly_large = df[
    (df['PET_BEHAVIOUR'] == 'Friendly') & 
    (df['PET_SIZE'] == 'large')
]
print(f"Friendly large dogs: {len(friendly_large)}")
```

---

### `MEETUP_LOCATIONS.csv`
**Meetup Venue Information**

#### Statistics
- **Total Records**: 50 locations
- **Area**: Hoboken, NJ (07030 ZIP code)
- **File Size**: ~5 KB
- **Encoding**: UTF-8

#### Schema

| Column Name     | Type    | Description                       | Example                |
|-----------------|---------|-----------------------------------|------------------------|
| S_NO            | Integer | Unique location ID (Primary Key)  | 1, 2, 3, ...          |
| ZIP_CODE        | String  | ZIP code                          | "07030"               |
| NAME_LOC        | String  | Location name                     | "Viaduct Park"        |
| ADDRESS         | String  | Street address                    | "1333 Madison Street" |
| DOG_PARK        | Boolean | Is it a dog park? (TRUE/FALSE)    | TRUE, FALSE           |
| RESTAURANT      | Boolean | Is it pet-friendly dining?        | TRUE, FALSE           |
| GROOMER         | Boolean | Is it a grooming service?         | TRUE, FALSE           |
| WALKING_PATH    | Boolean | Has walking paths?                | TRUE, FALSE           |
| CAFE            | Boolean | Is it a café?                     | TRUE, FALSE           |
| INDOOR          | Boolean | Indoor facility?                  | TRUE, FALSE           |
| OUTDOOR         | Boolean | Outdoor facility?                 | TRUE, FALSE           |

#### Sample Data
```csv
S_NO,ZIP_CODE,NAME_LOC,ADDRESS,DOG_PARK,RESTAURANT,GROOMER
1,"07030",Viaduct Park Dog Park,"1333 Madison Street, HOBOKEN",TRUE,FALSE,FALSE
2,"07030",Church Square Park,"401-449 Willow Avenue, HOBOKEN",TRUE,FALSE,FALSE
11,"07030",Elysian Cafe,"1001 Washington St, Hoboken",FALSE,TRUE,FALSE
17,"07030",Be Happy Dog,"235 Hudson Street, HOBOKEN",FALSE,FALSE,TRUE
```

#### Location Types

**Dog Parks (7 locations)**
- Viaduct Park Dog Park
- Church Square Park
- Stevens Park
- Southwest Park
- Shipyard Dog Park
- Maxwell Dog Park
- Elysian Park Dog Run

**Restaurants (6 locations)**
- Black Bear Bar & Grill
- Napoli's Brick Oven Pizza
- Blue Eyes Restaurant
- Empire Coffee & Tea Company
- Onieal's

**Groomers (5 locations)**
- Be Happy Dog
- Foofie Poochies
- Luv K9
- Playful Paws Grooming Salon + Daycare
- Woof Gang Bakery + Grooming

**Walking Paths (10 locations)**
- Hoboken's Sinatra Field
- Hoboken's Sinatra Drive
- Hudson Tea Building Area
- Various parks with walking paths

**Cafés (1 location)**
- Elysian Cafe

#### Data Quality
- ✅ All addresses in Hoboken, NJ
- ✅ Valid ZIP codes
- ✅ Location types properly categorized
- ✅ No duplicate locations
- ⚠️  Some empty rows (22-50) for future expansion

#### Suitability for Playdates

**Best for Playdates:**
- Dog Parks (open space, other dogs)
- Restaurants (social setting, food available)

**Not for Playdates:**
- Groomers (service-oriented, not social)

#### Usage
```python
import pandas as pd

# Load location data
df = pd.read_csv('MEETUP_LOCATIONS.csv')

# Find dog parks
dog_parks = df[df['DOG_PARK'] == True]
print(f"Dog parks: {len(dog_parks)}")

# Find pet-friendly restaurants
restaurants = df[df['RESTAURANT'] == True]
print(f"Restaurants: {len(restaurants)}")

# Suitable playdate locations (dog parks OR restaurants)
suitable = df[(df['DOG_PARK'] == True) | (df['RESTAURANT'] == True)]
print(f"Suitable locations: {len(suitable)}")
```

---

## 🔄 Data Flow

### From CSV to Database

```
CSV Files
  ↓
pandas.read_csv()
  ↓
DataFrame
  ↓
df.to_sql()
  ↓
SQLite Database (playdate.db)
  ↓
Database Managers (UserManager, PetManager, LocationManager)
  ↓
Model Objects (User, Pet, Location)
  ↓
Dash Application
```

### Database Initialization

```python
# In init_database.py or data_loader.py
import pandas as pd
import sqlite3

# Read CSV
df = pd.read_csv('USER-DATA.csv')

# Connect to database
conn = sqlite3.connect('playdate.db')

# Load data
df.to_sql('users', conn, if_exists='replace', index=False)

conn.close()
```

---

## 📈 Data Relationships

### Entity Relationship

```
USER (1) ──────────── (0..1) PET
  │                             │
  │                             │
  │                             │
  └─────────(n)───────(n)───────┘
                 │
                 │
            PLAYDATE
                 │
                 │
                (n)
                 │
            LOCATION
```

**Relationships:**
- One user can own one pet (1:1)
- Users can have multiple playdates (1:n)
- Playdates occur at locations (n:1)

### Data Integrity

**Primary Keys:**
- USER-DATA.csv: `S_NO`
- MEETUP_LOCATIONS.csv: `S_NO`

**Foreign Keys:**
- PET-DATA.csv: `S_NO` references USER-DATA.csv

---

## 🛠️ Data Maintenance

### Adding New Users

1. Get next available S_NO: `SELECT MAX(S_NO) FROM users` + 1
2. Ensure unique email address
3. Add to CSV file with all required fields
4. Re-initialize database or add directly to DB

### Adding New Pets

1. Use existing user's S_NO
2. Ensure all required fields are filled
3. Verify behavior is "Friendly" or "Not Friendly"
4. Verify size is "small", "medium", or "large"

### Adding New Locations

1. Get next available S_NO
2. Add Hoboken address
3. Set appropriate boolean flags
4. Use consistent formatting for addresses

---

## 🔍 Data Validation

### Required Fields

**USER-DATA.csv:**
- S_NO, USER_FIRST_NAME, USER_LAST_NAME, email, password
- USER_LOCATION, USER_CONTACT

**PET-DATA.csv:**
- S_NO, PET_NAME, PET_AGE, PET_BEHAVIOUR, PET_SIZE

**MEETUP_LOCATIONS.csv:**
- S_NO, NAME_LOC, ADDRESS
- At least one location type flag (DOG_PARK, RESTAURANT, etc.)

### Data Type Validation

```python
# Validate user age
df['USER_DOB'] = pd.to_datetime(df['USER_DOB'], format='%d-%m-%Y')

# Validate pet age (should be positive number)
assert (df['PET_AGE'] >= 0).all(), "Pet ages must be positive"

# Validate email format
assert df['email'].str.contains('@').all(), "Invalid email format"

# Validate behavior values
valid_behaviors = ['Friendly', 'Not Friendly']
assert df['PET_BEHAVIOUR'].isin(valid_behaviors).all()
```

---

## 📊 Data Export

### Export Filtered Data

```python
import pandas as pd

# Load data
df = pd.read_csv('USER-DATA.csv')

# Filter for specific location
hoboken_users = df[df['USER_LOCATION'] == 'Hollandfort']

# Export to new CSV
hoboken_users.to_csv('hoboken_users.csv', index=False)
```

### Export Database to CSV

```python
import sqlite3
import pandas as pd

# Connect to database
conn = sqlite3.connect('../src/playdate.db')

# Export table to CSV
df = pd.read_sql_query("SELECT * FROM users", conn)
df.to_csv('users_export.csv', index=False)

conn.close()
```

---

## 🔒 Data Privacy

### Sensitive Information

**Stored in CSV:**
- User passwords (should be hashed in production)
- Email addresses
- Phone numbers
- Home locations

**Privacy Features:**
- `HIDE_MY_NAME` flag allows partial name display
- Contact information only visible after match confirmation

### Production Recommendations

⚠️  **Security Notes:**
1. Passwords should be hashed (bcrypt, Argon2)
2. Email addresses should be validated
3. Consider GDPR/CCPA compliance
4. Implement data encryption at rest
5. Add user data deletion capability

---

## 📝 Data Format Standards

### Naming Conventions

- Column names: UPPERCASE with underscores
- File names: UPPERCASE with hyphens
- Boolean values: "TRUE"/"FALSE" or "Yes"/"No"
- Dates: DD-MM-YYYY format

### Data Consistency

- Pet sizes: lowercase ("small", "medium", "large")
- Locations: Include city name in address
- Missing values: Use empty string or "Unknown"

---

## 🚀 Quick Reference

### Load All Data

```python
import pandas as pd

users = pd.read_csv('USER-DATA.csv')
pets = pd.read_csv('PET-DATA.csv')
locations = pd.read_csv('MEETUP_LOCATIONS.csv')

print(f"Users: {len(users)}")
print(f"Pets: {len(pets)}")
print(f"Locations: {len(locations)}")
```

### Common Queries

```python
# Find users with multiple pets
multi_pet_owners = users[users['NO_OF_PETS'] > 1]

# Find puppies (< 1 year old)
puppies = pets[pets['PET_AGE'] < 1.0]

# Find dog parks
dog_parks = locations[locations['DOG_PARK'] == True]

# Find friendly large dogs
friendly_large = pets[
    (pets['PET_BEHAVIOUR'] == 'Friendly') & 
    (pets['PET_SIZE'] == 'large')
]
```

---

**Data Last Updated**: December 9, 2025  
**Total Records**: 4,056 (3,005 users + 1,001 pets + 50 locations)  
**Database Size**: ~1.5 MB
