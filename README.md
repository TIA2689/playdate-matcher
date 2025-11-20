# playdate-matcher
Repository for Python Project (551 -C)
**Pet Pal Playdate Matcher – Team 8**

A Python-based system that helps pets find suitable friends for safe, fun, personality-compatible playdates.
Built by **Titir** & **Elif**.

**Overview**

This project matches pets for friendship-based playdates, considering their personalities, play styles, energy levels, and owner preferences.
Users can either:

1. Browse compatible pet pals, or

2. Let the algorithm recommend a pet friend + activity + possible playdate location.

The app runs through a **Dash web interface**, uses **Pandas** for all data handling, and stores information in an **SQLite** database.

```
/data/
    users.csv
    pets.csv
    locations.csv

/database/
    playdate.db

/src/
    app.py                  # Dash GUI
    match_algorithm.py      # Matching logic
    data_loader.py          # Imports & cleaning
    utils.py
```

README.md
