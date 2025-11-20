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
    app.py              # Dash GUI + layout + callbacks
    match_algorithm.py  # Compatibility scoring + match ranking
    data_loader.py      # DB managers, CSV/SQL loaders, data prep
    models.py           # Pet, User, Location classes (data models)
    utils.py            # Small helper functions

```

README.md
