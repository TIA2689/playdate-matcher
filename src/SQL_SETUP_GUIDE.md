# 🗄️ SQLite Database Setup Guide

Quick guide to get your database running.

---

## TL;DR - Quick Start

1. Make sure CSV files are in the same folder as `app.py`
2. Run `python init_database.py` 
3. Run `python app.py`
4. Done! Database auto-created from CSVs

---

## What Happens

### First Time Running
```bash
python app.py
```

The app automatically:
- Looks for `playdate.db` 
- If missing, reads the 3 CSV files
- Creates database with 3 tables: `users`, `pets`, `locations`
- Loads all CSV data into SQLite
- Ready to use!

### After That
- Database already exists
- Just connects and uses it
- No CSV reading needed

---

## Files You Need

```
playdate-matcher/
├── app.py
├── data_loader.py          ← Handles all database stuff
├── models.py
├── init_database.py        ← Optional: manual DB creation
├── playdate.db             ← Auto-created (SQLite database)
├── USER-DATA.csv           ← Your data
├── PET-DATA.csv           
└── MEETUP_LOCATIONS.csv
```

---

## Database Tables

**users** - All user accounts  
**pets** - All pet profiles  
**locations** - Meetup spots in Hoboken

---

## New User Signup Flow

Old way: Write to CSV  
New way: Write to database

```python
# What happens when someone signs up:
1. Fill out form
2. App gets next available user ID from database
3. Save user → database
4. Save pet → database
5. Login works immediately
```

---

## Testing It Works

### Check database was created:
```bash
# You should see playdate.db file
ls -la playdate.db
```

### Test signup:
1. Go to signup page
2. Create account + add pet
3. Try logging in
4. Should work!

---

## Common Issues

**"CSV file not found"**  
→ Put CSVs in same folder as app.py

**"Database locked"**  
→ Close app and restart

**"No tables found"**  
→ Delete playdate.db and restart app

**"Can't login after signup"**  
→ Check terminal for error messages

---

## Why SQLite?

- ✅ No CSV file corruption
- ✅ Faster than reading CSVs
- ✅ Professional database approach  
- ✅ Meets project requirements
- ✅ Data persistence works properly

---

## Manual Database Reset

If you need to start fresh:

```bash
# Delete database
rm playdate.db

# Restart app (will recreate from CSVs)
python app.py
```

---

## That's It!

The database handles itself. You don't need to manage anything manually.

Just run the app and it works. 🚀
