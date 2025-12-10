# playdate-matcher
Repository for Python Project (551 -C)
**Playdate Matcher For Dog Owners– Team 8**

A Python-based system that helps pets find suitable friends for safe, fun, personality-compatible playdates.
Built by **Titir** & **Elif**.

## Contact

For questions or feedback, please contact:
- Titir's Email: ttalukde1@stevens.edu
- Elif's Email: earioz@stevens.edu

**Overview**

This project pairs pets and their owners for friendship-based playdates, taking into account their size, health conditions, energy levels, and owner preferences.
Users can either:

1. Browse for pet-friendly environments

2. Let the algorithm recommend an owner-dog pair that the user can either favorite or schedule and send the recipient owner an invitation to meet.

The app operates through a **Dash web interface**, utilizes **Pandas** for data handling, and stores information in an **SQLite** database.



### Key Features
- 🔐 **User Authentication** - New users can sign up with email/password  and then log in with the same pair of email/password 
- 🐕 **Pet Information** - Detailed pet information can be found with the owner's information (such as breed, age, size, behavior, health)
- 🎯 **Matching Algorithm** - Compatibility scoring (0-100) based on:
  - Behavior compatibility (40 points) (if both dogs or either one is friendly or not friendly)
  - Size matching (25 points) (small, medium, large)
  - Age similarity (20 points) (puppy or mature dogs might not be compatible with each other)
  - Health status (15 points) 
- ⭐ **Favorites System** - This button allows users to save preferred matches or future conventions
- 📅 **Playdate Scheduling** - This basically sends the other user an invitation to meet
- 📍 **Location Finder** - Discover pet-friendly places (parks, cafes, restaurants) for now only in Hoboken
- 👤 **User Profiles** - View and manage personal information

- Starting with this URL ; http://127.0.0.1:8050/

If desired, it can be checked with the first 5 users' login data.

```
email              Password
user1@example.com	 Iz0yUBIzyA0M
user2@example.com	 GLHgBgmBQldI
user3@example.com	 nY2LcBMo3gl0
user4@example.com	 QghOxpYEL0H7
user5@example.com	 zzVpLbgxx2AS

'''
PetPlayDateMatcher/
├── README.md                    ← Main project README
├── requirements.txt             ← Dependencies
│
├── data/
│   ├── README.md               ← Rename data_README.md to this
│   ├── USER-DATA.csv
│   ├── PET-DATA.csv            ← Replace with new one!
│   └── MEETUP_LOCATIONS.csv
│
├── src/
│   ├── README.md               ← Rename src_README.md to this
│   ├── app.py
│   ├── data_loader.py          ← You already have this
│   ├── models.py
│   └── init_database.py
│
└── tests/
    ├── README.md               ← Rename tests_README.md to this
    ├── conftest.py
    ├── test_models.py
    ├── test_data_loader.py
    └── test_compatibility.py
'''
```

README.md
