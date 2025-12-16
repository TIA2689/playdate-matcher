# Dash front-end: connects to match_algorithm + data_loader to display user–pet matches.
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

# elif update
from data_loader import PetManager, LocationManager, UserManager

import pandas as pd
import os

# FIXED: Use current directory for CSV storage instead of relative path
csv_path = os.path.join(os.getcwd(), 'USER-DATA.csv')
print(f"📁 CSV Path: {csv_path}")
print(f"📁 Exists: {os.path.exists(csv_path)}")

if os.path.exists(csv_path):
    df = pd.read_csv(csv_path)
    print(f"📊 Columns: {df.columns.tolist()}")
    if len(df) > 0:
        print(f"📊 First row:\n{df.iloc[0]}")

PET_MGR = PetManager()
LOC_MGR = LocationManager()
USER_MGR = UserManager()

#  creating app and server
# Initializing the main Dash application instance
app = dash.Dash(__name__, external_stylesheets=[dbc.themes.CERULEAN],
                suppress_callback_exceptions=True)

# Extracts the underlying Flask server instance from the Dash app.
# This is necessary if you want to deploy the application or add custom routes/handling
# that are specific to the Flask framework.
server = app.server

CUSTOM_CSS = """
.main-header { font-size: 3rem; color: #FF6B6B; text-align: center; margin-bottom: 2rem; }
.match-score { background-color: #4CAF50; color: white; padding: 0.5rem 1rem; border-radius: 20px; font-weight: bold; display: inline-block; }
.btn-primary { background-color: #FF6B6B !important; border-color: #FF6B6B !important; }
.sidebar-sticky { position: sticky; top: 0; height: 100vh; padding-top: 20px; }
"""

# Initial State
app_data: Dict[str, Any] = {
    'logged_in': False,
    'current_user': None,
    'favorites': [],
    'playdates': []
}


#  Page Layouts

#  Authentication Layouts (Login/Signup)
# Defining the function that generates the entire HTML layout for the login page.
def login_layout():
    return dbc.Container([
        html.H1("🐾 Pawsome Playdates", className="main-header"),
        html.H3("Welcome Back! 🐕", className="mb-4 text-center"),
        dbc.Row(dbc.Col(dbc.Card(dbc.CardBody([
            html.H4("Login", className="card-title"),
            dbc.Input(id="login-email", type="email", placeholder="Email", className="mb-3"),
            dbc.Input(id="login-password", type="password", placeholder="Password", className="mb-3"),
            dbc.Button("Login", id="login-button", color="primary", className="w-100 mb-3"),
            html.Div(id="login-output", className="text-center mb-2"),
            html.Hr(),
            dbc.Button("Don't have an account? Sign Up", id="goto-signup-button", color="secondary", outline=True,
                       className="w-100"),
        ]), className="p-4"), width=6, lg=4, className="mx-auto"))
    ], className="mt-5")


# Defining the function that generates the entire HTML layout for the sign-up page.
def signup_layout():
    return dbc.Container([
        html.H1("🐾 Pawsome Playdates", className="main-header"),
        html.H3("Join Us! 🐕", className="mb-4 text-center"),
        dbc.Row(dbc.Col(dbc.Card(dbc.CardBody([
            html.H4("Create Your Account", className="card-title"),

            # Personal Information
            html.H6("Personal Information", className="mt-3 mb-2"),
            dbc.Input(id="signup-first-name", type="text", placeholder="First Name", className="mb-2"),
            dbc.Input(id="signup-last-name", type="text", placeholder="Last Name", className="mb-2"),
            dbc.Input(id="signup-email", type="text", placeholder="email", className="mb-2"),
            dbc.Input(id="signup-dob", type="number", placeholder="Date of Birth (YYYYMMDD, e.g., 19900515)",
                      className="mb-2", min=19000101, max=20241231),
            dbc.Select(
                id="signup-gender", placeholder="Gender",
                options=[
                    {"label": "Select Gender", "value": "", "disabled": True},
                    {"label": "Female", "value": "Female"},
                    {"label": "Male", "value": "Male"},
                    {"label": "Prefer not to answer", "value": "Prefer not to answer"}
                ],
                value="",
                className="mb-2"
            ),
            dbc.Input(id="signup-contact", type="tel", placeholder="Phone Number (10 digits)", className="mb-2",
                      maxLength=10, pattern="[0-9]{10}"),
            dbc.Select(
                id="signup-location", placeholder="Location",
                options=[
                    {"label": "Select Hoboken Neighborhood", "value": "", "disabled": True},
                    {"label": "Castle Point", "value": "Castle Point"},
                    {"label": "Church Square Park", "value": "Church Square Park"},
                    {"label": "Downtown", "value": "Downtown"},
                    {"label": "Midtown", "value": "Midtown"},
                    {"label": "Uptown", "value": "Uptown"},
                    {"label": "Northwest", "value": "Northwest"}
                ],
                value="",
                className="mb-3"
            ),

            # Background Information
            html.H6("Background", className="mt-3 mb-2"),
            dbc.Select(
                id="signup-education", placeholder="Education Background",
                options=[
                    {"label": "Education Level", "value": "", "disabled": True},
                    {"label": "High School", "value": "High School"},
                    {"label": "Bachelor", "value": "Bachelor"},
                    {"label": "Master", "value": "Master"},
                    {"label": "PhD", "value": "PhD"}
                ],
                value="",
                className="mb-2"
            ),
            dbc.Select(
                id="signup-diet", placeholder="Dietary Preference",
                options=[
                    {"label": "Dietary Preference", "value": "", "disabled": True},
                    {"label": "Regular", "value": "Regular"},
                    {"label": "Pescatarian", "value": "Pescatarian"},
                    {"label": "Vegetarian", "value": "Vegetarian"},
                    {"label": "Vegan", "value": "Vegan"},
                    {"label": "Keto", "value": "Keto"}
                ],
                value="",
                className="mb-3"
            ),

            # Pet Information
            html.H6("Pet Information", className="mt-3 mb-2"),
            dbc.Select(
                id="signup-num-pets", placeholder="Number of Pets",
                options=[
                    {"label": "Number of Pets", "value": "", "disabled": True},
                    {"label": "1", "value": 1},
                    {"label": "2", "value": 2},
                    {"label": "3", "value": 3},
                    {"label": "4+", "value": 4}
                ],
                value="",
                className="mb-2"
            ),
            dbc.Select(
                id="signup-first-time-owner", placeholder="First Time Owner?",
                options=[
                    {"label": "First Time Owner?", "value": "", "disabled": True},
                    {"label": "Yes", "value": "Yes"},
                    {"label": "No", "value": "No"}
                ],
                value="",
                className="mb-3"
            ),

            # Introduction Essay
            html.H6("Tell Us About Yourself", className="mt-3 mb-2"),
            dbc.Textarea(
                id="signup-intro-essay",
                placeholder="Introduce yourself and your pet(s)... (max 300 words)",
                className="mb-2",
                style={'minHeight': '120px'},
                maxLength=2000
            ),
            html.Small(id="essay-word-count", className="text-muted mb-3"),

            # Privacy Settings
            html.H6("Privacy", className="mt-3 mb-2"),
            dbc.Select(
                id="signup-hide-name", placeholder="Hide My Last Name?",
                options=[
                    {"label": "Hide My Last Name?", "value": "", "disabled": True},
                    {"label": "Yes, keep it private", "value": "Yes"},
                    {"label": "No, show my name", "value": "No"}
                ],
                value="",
                className="mb-3"
            ),

            # Password
            html.H6("Security", className="mt-3 mb-2"),
            dbc.Input(id="signup-password", type="password", placeholder="Password", className="mb-2"),
            dbc.Input(id="signup-password-confirm", type="password", placeholder="Confirm Password", className="mb-3"),

            dbc.Button("Sign Up", id="signup-button", color="primary", className="w-100 mb-3"),
            html.Div(id="signup-output", className="text-center mb-2"),
            html.Hr(),
            dbc.Button("Already have an account? Login", id="goto-login-button", color="secondary", outline=True,
                       className="w-100"),
        ]), className="p-4"), width=8, lg=6, className="mx-auto"))
    ], className="mt-5", style={'maxHeight': '90vh', 'overflowY': 'auto'})


def pet_registration_layout(user_name: str):
    """Pet registration form after user signup"""
    return dbc.Container([
        html.H1("🐾 Register Your Pet", className="main-header"),
        html.H3(f"Almost done, {user_name}! Tell us about your furry friend 🐕", className="mb-4 text-center"),
        dbc.Row(dbc.Col(dbc.Card(dbc.CardBody([
            html.H4("Pet Information", className="card-title"),

            dbc.Input(id="pet-name", type="text", placeholder="Pet Name", className="mb-2"),
            dbc.Input(id="pet-age", type="number", placeholder="Pet Age (years)", className="mb-2", min=0, max=25,
                      step=0.5),

            dbc.Select(
                id="pet-gender",
                options=[
                    {"label": "Pet Gender", "value": "", "disabled": True},
                    {"label": "Female", "value": "Female"},
                    {"label": "Male", "value": "Male"}
                ],
                value="",
                className="mb-2"
            ),

            dbc.Input(id="pet-breed", type="text", placeholder="Pet Breed", className="mb-2"),
            dbc.Input(id="pet-color", type="text", placeholder="Pet Color", className="mb-2"),

            dbc.Select(
                id="pet-behavior",
                options=[
                    {"label": "Pet Behavior", "value": "", "disabled": True},
                    {"label": "Friendly", "value": "Friendly"},
                    {"label": "Not Friendly", "value": "Not Friendly"}
                ],
                value="",
                className="mb-2"
            ),

            dbc.Select(
                id="pet-size",
                options=[
                    {"label": "Pet Size", "value": "", "disabled": True},
                    {"label": "Small", "value": "small"},
                    {"label": "Medium", "value": "medium"},
                    {"label": "Large", "value": "large"}
                ],
                value="",
                className="mb-2"
            ),

            dbc.Select(
                id="pet-health",
                options=[
                    {"label": "Good Health?", "value": "", "disabled": True},
                    {"label": "Yes", "value": "Yes"},
                    {"label": "No", "value": "No"}
                ],
                value="",
                className="mb-2"
            ),

            dbc.Select(
                id="pet-fur-length",
                options=[
                    {"label": "Fur Length", "value": "", "disabled": True},
                    {"label": "Small", "value": "small"},
                    {"label": "Medium", "value": "medium"},
                    {"label": "Large", "value": "large"},
                    {"label": "Wirehaired", "value": "wirehaired"}
                ],
                value="",
                className="mb-2"
            ),

            dbc.Textarea(
                id="pet-description",
                placeholder="Tell us about your dog... (personality, habits, favorite activities)",
                className="mb-3",
                style={'minHeight': '100px'}
            ),

            dbc.Button("Complete Registration", id="pet-registration-button", color="primary", className="w-100 mb-3"),
            html.Div(id="pet-registration-output", className="text-center mb-2"),

        ]), className="p-4"), width=6, lg=5, className="mx-auto"))
    ], className="mt-5")


#  Main App Layout Shell

def create_main_layout(user_data: Dict[str, Any], current_page: str):
    """Generates the main app layout with content."""
    sidebar = dbc.Col([
        html.H3(f"Welcome, {user_data.get('USER_FIRST_NAME', 'User')}! 👋", className="mt-3"),
        html.P(f"📍 {user_data.get('USER_LOCATION', 'N/A')}", className="text-muted"),
        html.Hr(),
        dbc.Nav([
            dbc.NavLink("🏠 Home", href="/", active=(current_page == 'home'), id="nav-home", n_clicks=0),
            dbc.NavLink("🐕 Find Matches", href="/matches", active=(current_page == 'matches'), id="nav-matches",
                        n_clicks=0),
            dbc.NavLink("⭐ Favorites", href="/favorites", active=(current_page == 'favorites'), id="nav-favorites",
                        n_clicks=0),
            dbc.NavLink("📅 My Playdates", href="/playdates", active=(current_page == 'playdates'), id="nav-playdates",
                        n_clicks=0),
            dbc.NavLink("📍 Locations", href="/locations", active=(current_page == 'locations'), id="nav-locations",
                        n_clicks=0),
            dbc.NavLink("👤 Profile", href="/profile", active=(current_page == 'profile'), id="nav-profile", n_clicks=0),
        ], vertical=True, pills=True, className="mb-4"),
        html.Hr(),
        dbc.Button("Logout", id="logout-button", color="danger", className="w-100"),
    ], width=2, className="bg-light sidebar-sticky p-3", style={'minHeight': '100vh'})

    content = dbc.Col(id='app-content', width=10, className="p-4")
    hidden_link_click = html.Div(id='hidden-link-click', style={'display': 'none'})

    return dbc.Row([sidebar, content, hidden_link_click], className="g-0")


def find_matches_content(user_data: Dict[str, Any], store_data: Dict[str, Any]):
    """Find matches page layout, and then pulling live user pet data."""
    user_id = user_data['S_NO']
    user_pet = PET_MGR.get_user_pet(user_id)

    if user_pet is None:
        return dbc.Alert("No pet found for your account (ID: {}). Please register a pet!".format(user_id),
                         color="warning")

    pet_info_card = dbc.Card(dbc.CardBody([
        html.H5("🐾 Your Pet: {}".format(user_pet.name), className="card-title"),
        html.P("Breed: {}".format(user_pet.breed)),
        html.P("Age: {} years".format(user_pet.age)),
        html.P("Size: {}".format(user_pet.size)),
        html.P("Behavior: {}".format(user_pet.behavior)),
    ]), color="info", outline=True, className="mb-4")

    # Filter section - GÜNCELLENMIŞ KISIM
    filter_section = html.Div([
        html.H3("🎛️ Advanced Filters"),
        dbc.Row([
            dbc.Col(dcc.Dropdown(
                id="filter-behavior",
                options=["All", "Friendly", "Not Friendly"],
                value="All",
                placeholder="Behavior"
            ), md=2),
            dbc.Col(dcc.Dropdown(
                id="filter-size",
                options=["All", "small", "medium", "large"],
                value="All",
                placeholder="Size"
            ), md=2),
            dbc.Col(dbc.Input(
                id="filter-min-age",
                type="number",
                value=0.0,
                min=0.0,
                max=15.0,
                placeholder="Min Age"
            ), md=2),
            dbc.Col(dbc.Input(
                id="filter-max-age",
                type="number",
                value=15.0,
                min=0.0,
                max=15.0,
                placeholder="Max Age"
            ), md=2),
            dbc.Col(dcc.Dropdown(
                id="filter-min-score",
                options=[
                    {"label": "All Matches (0+)", "value": 0},
                    {"label": "Good (60+)", "value": 60},
                    {"label": "Great (80+)", "value": 80},
                    {"label": "Excellent (90+)", "value": 90}
                ],
                value=80,
                placeholder="Min Score"
            ), md=3),
        ], className="mb-4"),
        dbc.Button("🔍 Find Matches", id="find-matches-button", color="primary", className="w-100 mb-4"),
    ])

    return html.Div([
        html.H1("🐕 Find Playdate Matches", className="main-header"),
        pet_info_card,
        filter_section,
        dcc.Loading(id="loading-matches", children=html.Div(id="matches-output"))
    ])

def home_content(store_data: Dict[str, Any]):
    # getting data from statistics
    pets_data = PET_MGR.get_all_pets_data()
    locations_data = LOC_MGR.get_all_locations_data()

    pets_df = pd.DataFrame(pets_data)
    locations_df = pd.DataFrame(locations_data)

    total_pets = len(pets_df) if not pets_df.empty else 0
    friendly_pets = len(pets_df[pets_df['PET_BEHAVIOUR'] == 'Friendly']) if not pets_df.empty else 0
    dog_parks = len(locations_df[locations_df['DOG_PARK'] == 1]) if not locations_df.empty else 0
    my_favorites = len(store_data.get('favorites', []))

    stats_cards = dbc.Row([
        dbc.Col(dbc.Card(dbc.CardBody([html.H5("Total Pets"), html.H2(total_pets)]), color="info", outline=True), md=3),
        dbc.Col(
            dbc.Card(dbc.CardBody([html.H5("Friendly Pets"), html.H2(friendly_pets)]), color="success", outline=True),
            md=3),
        dbc.Col(dbc.Card(dbc.CardBody([html.H5("Dog Parks"), html.H2(dog_parks)]), color="warning", outline=True),
                md=3),
        dbc.Col(dbc.Card(dbc.CardBody([html.H5("My Favorites"), html.H2(my_favorites)]), color="danger", outline=True),
                md=3),
    ], className="mb-4")

    # Welcome section
    welcome_section = dbc.Card(dbc.CardBody([
        html.H3("🐾 Welcome to Pawsome Playdates!", className="text-center mb-4"),
        html.P(
            "Let's find you and your dog the perfect playdate! Discover compatible furry friends in your neighborhood "
            "and explore pet-friendly locations where you can enjoy quality time together.",
            className="text-center lead mb-4"
        ),
        dbc.Row([
            dbc.Col(
                dbc.Card(dbc.CardBody([
                    html.H5("🐕 Find Matches", className="card-title text-center"),
                    html.P(
                        "Browse through our community of dogs and find the perfect playdate match based on size, "
                        "age, behavior, and compatibility.",
                        className="text-center"
                    ),
                    dbc.Button("Start Matching", id="quick-action-matches", color="primary",
                              className="w-100 mt-2", n_clicks=0)
                ]), className="h-100"),
                md=6,
                className="mb-3"
            ),
            dbc.Col(
                dbc.Card(dbc.CardBody([
                    html.H5("📍 Explore Locations", className="card-title text-center"),
                    html.P(
                        "Check out dog parks, pet-friendly restaurants, cafes, and other locations where you and "
                        "your furry friend can have fun together!",
                        className="text-center"
                    ),
                    dbc.Button("Browse Locations", id="quick-action-locations", color="success",
                              className="w-100 mt-2", n_clicks=0)
                ]), className="h-100"),
                md=6,
                className="mb-3"
            ),
        ])
    ]), className="mb-4", color="light")

    return html.Div([
        html.H1("🐾 Dashboard", className="main-header"),
        stats_cards,
        welcome_section
    ])


def content_placeholder(title: str):
    return html.Div([html.H1(title, className="main-header"), dbc.Alert(
        f"Content for {title} page is implemented in the router but the detailed layout is a placeholder.",
        color="warning")])


def profile_content(user_data: Dict[str, Any]):
    """User profile page showing all user information"""

    return html.Div([
        html.H1("👤 My Profile", className="main-header"),

        # Personal Information Card
        dbc.Card([
            dbc.CardHeader(html.H4("Personal Information")),
            dbc.CardBody([
                dbc.Row([
                    dbc.Col([
                        html.P([html.Strong("Name: "),
                                f"{user_data.get('USER_FIRST_NAME', '')} {user_data.get('USER_LAST_NAME', '')}"]),
                        html.P([html.Strong("Email: "), user_data.get('email', 'N/A')]),
                        html.P([html.Strong("Date of Birth: "), user_data.get('USER_DOB', 'N/A')]),
                        html.P([html.Strong("Gender: "), user_data.get('USER_GENDER', 'N/A')]),
                    ], md=6),
                    dbc.Col([
                        html.P([html.Strong("Location: "), user_data.get('USER_LOCATION', 'N/A')]),
                        html.P([html.Strong("Contact: "), user_data.get('USER_CONTACT', 'N/A')]),
                        html.P([html.Strong("Education: "), user_data.get('USER_EDU', 'N/A')]),
                        html.P([html.Strong("Diet: "), user_data.get('USER_DIET', 'N/A')]),
                    ], md=6),
                ])
            ])
        ], className="mb-4"),

        # Pet Information Card
        dbc.Card([
            dbc.CardHeader(html.H4("Pet Information")),
            dbc.CardBody([
                html.P([html.Strong("Number of Pets: "), str(user_data.get('NO_OF_PETS', 'N/A'))]),
                html.P([html.Strong("First Time Owner: "), user_data.get('FIRST_TIME_OWNER', 'N/A')]),
            ])
        ], className="mb-4"),

        # Introduction Card
        dbc.Card([
            dbc.CardHeader(html.H4("About Me")),
            dbc.CardBody([
                html.P(user_data.get('INTRO_ESSAY_1', 'No introduction provided yet.'))
            ])
        ], className="mb-4"),

        # Privacy Settings Card
        dbc.Card([
            dbc.CardHeader(html.H4("Privacy Settings")),
            dbc.CardBody([
                html.P([html.Strong("Hide Last Name: "), user_data.get('HIDE_MY_NAME', 'No')])
            ])
        ], className="mb-4"),

        # Edit Button (optional)
        dbc.Button("Edit Profile", color="primary", className="mt-3", disabled=True),
        html.Small(" (Coming soon)", className="text-muted")
    ])


def locations_content(store_data: Dict[str, Any]):
    """Pet-friendly locations page with filtering"""

    # Get all locations data
    locations_data = LOC_MGR.get_all_locations_data()

    # 🔍 DEBUG
    print(f"🔍 locations_data type: {type(locations_data)}")
    print(f"🔍 locations_data length: {len(locations_data) if locations_data else 'None'}")
    print(f"🔍 locations_data content: {locations_data[:2] if locations_data else 'Empty'}")

    if not locations_data:
        # FALLBACK: Try reading directly from CSV
        print("⚠️ No data from LocationManager, trying direct CSV read...")
        try:
            csv_path = os.path.join(os.getcwd(), 'MEETUP_LOCATIONS.csv')
            print(f"📁 CSV path: {csv_path}")
            print(f"📁 CSV exists: {os.path.exists(csv_path)}")

            if os.path.exists(csv_path):
                locations_df = pd.read_csv(csv_path)
                locations_data = locations_df.to_dict('records')
                print(f"✅ Loaded {len(locations_data)} locations from CSV directly!")
            else:
                return dbc.Alert(f"CSV not found at: {csv_path}", color="danger")
        except Exception as e:
            return dbc.Alert(f"Error loading locations: {str(e)}", color="danger")

    if not locations_data:
        return dbc.Alert("No locations found in the database.", color="warning")

    locations_df = pd.DataFrame(locations_data)

    # Statistics cards
    total_locations = len(locations_df)
    dog_parks = len(locations_df[locations_df['DOG_PARK'] == '1']) if 'DOG_PARK' in locations_df.columns else 0
    restaurants = len(locations_df[locations_df['RESTAURANT'] == '1']) if 'RESTAURANT' in locations_df.columns else 0
    cafes = len(locations_df[locations_df['CAFE'] == '1']) if 'CAFE' in locations_df.columns else 0

    stats_cards = dbc.Row([
        dbc.Col(dbc.Card(dbc.CardBody([
            html.H5("📍 Total Locations"),
            html.H2(total_locations)
        ]), color="primary", outline=True), md=3),
        dbc.Col(dbc.Card(dbc.CardBody([
            html.H5("🏞️ Dog Parks"),
            html.H2(dog_parks)
        ]), color="success", outline=True), md=3),
        dbc.Col(dbc.Card(dbc.CardBody([
            html.H5("🍽️ Restaurants"),
            html.H2(restaurants)
        ]), color="warning", outline=True), md=3),
        dbc.Col(dbc.Card(dbc.CardBody([
            html.H5("☕ Cafes"),
            html.H2(cafes)
        ]), color="info", outline=True), md=3),
    ], className="mb-4")

    # Filter section
    filter_section = dbc.Card(dbc.CardBody([
        html.H5("🔍 Filter Locations", className="mb-3"),
        dbc.Row([
            dbc.Col([
                dbc.Label("Location Type:"),
                dcc.Dropdown(
                    id="filter-location-type",
                    options=[
                        {"label": "All Types", "value": "all"},
                        {"label": "🏞️ Dog Parks", "value": "dog_park"},
                        {"label": "🍽️ Restaurants", "value": "restaurant"},
                        {"label": "✂️ Groomers", "value": "groomer"},
                        {"label": "🚶 Walking Paths", "value": "walking_path"},
                        {"label": "☕ Cafes", "value": "cafe"},
                    ],
                    value="all",
                    clearable=False
                )
            ], md=4),
            dbc.Col([
                dbc.Label("Environment:"),
                dcc.Dropdown(
                    id="filter-environment",
                    options=[
                        {"label": "All", "value": "all"},
                        {"label": "🏠 Indoor", "value": "indoor"},
                        {"label": "🌳 Outdoor", "value": "outdoor"},
                    ],
                    value="all",
                    clearable=False
                )
            ], md=4),
            dbc.Col([
                dbc.Label("ZIP Code:"),
                dbc.Input(
                    id="filter-zipcode",
                    type="text",
                    placeholder="Enter ZIP code",
                    className="mb-2"
                )
            ], md=4),
        ]),
        dbc.Button("🔍 Apply Filters", id="apply-location-filters", color="primary", className="w-100 mt-3")
    ]), className="mb-4")

    return html.Div([
        html.H1("📍 Pet-Friendly Locations", className="main-header"),
        stats_cards,
        filter_section,
        dcc.Loading(
            id="loading-locations",
            children=html.Div(id="locations-list-output")
        )
    ])


def favorites_content(store_data: Dict[str, Any]):
    """Favorites page showing saved pets"""
    favorite_ids = store_data.get('favorites', [])

    if not favorite_ids:
        return html.Div([
            html.H1("⭐ My Favorites", className="main-header"),
            dbc.Alert([
                html.H4("No favorites yet!", className="alert-heading"),
                html.P("Start adding pets to your favorites from the Find Matches page."),
                dbc.Button("🐕 Find Matches", id="goto-matches-from-favorites", color="primary", className="mt-2")
            ], color="info")
        ])

    # Get pet details for each favorite
    favorite_cards = []
    for pet_id in favorite_ids:
        pet = PET_MGR.get_pet(pet_id)
        if pet:
            owner = USER_MGR.get_user(pet.s_no)
            owner_name = owner.get_display_name() if owner else "Unknown Owner"

            card = dbc.Card(dbc.CardBody([
                dbc.Row([
                    dbc.Col([
                        html.H5(f"🐕 {pet.name}", className="card-title"),
                        html.P(f"Breed: {pet.breed}"),
                        html.P(f"Age: {pet.age} years"),
                        html.P(f"Size: {pet.size}"),
                    ], md=4),
                    dbc.Col([
                        html.P(f"Behavior: {pet.behavior}"),
                        html.P(f"Health: {pet.health}"),
                        html.P(f"Owner: {owner_name}"),
                    ], md=4),
                    dbc.Col([
                        dbc.Button("❌ Remove", id={'type': 'remove-favorite', 'index': pet_id},
                                   color="danger", outline=True, size="sm", className="mb-2 w-100"),
                        dbc.Button("📅 Schedule Playdate", id={'type': 'schedule-from-fav', 'index': pet_id},
                                   color="primary", size="sm", className="w-100"),
                    ], md=4, className="text-end"),
                ])
            ]), className="shadow-sm mb-3")
            favorite_cards.append(card)

    return html.Div([
        html.H1("⭐ My Favorites", className="main-header"),
        html.H4(f"You have {len(favorite_cards)} favorite pet(s)", className="mb-4"),
        *favorite_cards
    ])


def playdates_content(store_data: Dict[str, Any]):
    """Playdates page showing scheduled playdates"""
    playdate_ids = store_data.get('playdates', [])

    if not playdate_ids:
        return html.Div([
            html.H1("📅 My Playdates", className="main-header"),
            dbc.Alert([
                html.H4("No playdates scheduled yet!", className="alert-heading"),
                html.P("Start scheduling playdates from the Find Matches page."),
                dbc.Button("🐕 Find Matches", id="goto-matches-from-playdates", color="primary", className="mt-2")
            ], color="info")
        ])

    # Get pet details for each playdate
    playdate_cards = []
    for pet_id in playdate_ids:
        pet = PET_MGR.get_pet(pet_id)
        if pet:
            owner = USER_MGR.get_user(pet.s_no)
            owner_name = owner.get_display_name() if owner else "Unknown Owner"
            owner_contact = owner.contact if owner else "N/A"

            card = dbc.Card(dbc.CardBody([
                dbc.Row([
                    dbc.Col([
                        html.H5(f"🐕 {pet.name}", className="card-title"),
                        html.P(f"Breed: {pet.breed}"),
                        html.P(f"Age: {pet.age} years"),
                        html.P(f"Size: {pet.size}"),
                    ], md=3),
                    dbc.Col([
                        html.P(f"Behavior: {pet.behavior}"),
                        html.P(f"Owner: {owner_name}"),
                        html.P(f"Contact: {owner_contact}"),
                    ], md=3),
                    dbc.Col([
                        html.Div([
                            html.Strong("Status:", className="d-block mb-2"),
                            dbc.Badge("Pending", color="warning", className="mb-2"),
                            html.P("Waiting for confirmation", className="text-muted small")
                        ])
                    ], md=3),
                    dbc.Col([
                        dbc.Button("❌ Cancel", id={'type': 'cancel-playdate', 'index': pet_id},
                                   color="danger", outline=True, size="sm", className="w-100"),
                    ], md=3, className="text-end"),
                ])
            ]), className="shadow-sm mb-3")
            playdate_cards.append(card)

    return html.Div([
        html.H1("📅 My Playdates", className="main-header"),
        html.H4(f"You have {len(playdate_cards)} scheduled playdate(s)", className="mb-4"),
        *playdate_cards
    ])

#  Main Layout and Routing

app.layout = html.Div([
    dcc.Store(id='state-store', data={'logged_in': False, 'current_user': None, 'favorites': [], 'playdates': [],
                                      'current_page': 'login'}),

    dbc.Container(id='page-content', fluid=True)
])


#  Callbacks (Interactivity)

# 1. this is the main router
# 1. Router - Only reads state and displays appropriate page
@app.callback(
    Output('page-content', 'children'),
    Input('state-store', 'data')
)
def router(store_data):
    """Simple router - just reads state and displays appropriate page"""

    if not store_data['logged_in']:
        current_page = store_data.get('current_page', 'login')

        if current_page == 'signup':
            return signup_layout()
        elif current_page == 'pet-registration':
            user_name = store_data.get('temp_user_name', 'there')
            return pet_registration_layout(user_name)
        else:
            return login_layout()
    else:
        return create_main_layout(store_data['current_user'], store_data['current_page'])


# 2. for logging out
# 2. Logout Handler
@app.callback(
    Output('state-store', 'data', allow_duplicate=True),
    Input('logout-button', 'n_clicks'),
    State('state-store', 'data'),
    prevent_initial_call=True
)
def handle_logout(n_clicks, store_data):
    """this is for logout button"""
    if n_clicks:
        store_data.update({
            'logged_in': False,
            'current_user': None,
            'current_page': 'login'
        })
    return store_data


# 3. this is for sign up and login navigation in the web site
# 3. Signup/Login Navignation
@app.callback(
    Output('state-store', 'data', allow_duplicate=True),
    Input('goto-signup-button', 'n_clicks'),
    State('state-store', 'data'),
    prevent_initial_call=True
)
def handle_goto_signup(n_clicks, store_data):
    """this is for going to signup page"""
    if n_clicks:
        store_data['current_page'] = 'signup'
    return store_data


@app.callback(
    Output('state-store', 'data', allow_duplicate=True),
    Input('goto-login-button', 'n_clicks'),
    State('state-store', 'data'),
    prevent_initial_call=True
)
def handle_goto_login(n_clicks, store_data):
    """this is for going to login page"""
    if n_clicks:
        store_data['current_page'] = 'login'
    return store_data


# 4. this is for log in logic
# 4. Login Logic
@app.callback(
    Output('login-output', 'children'),
    Output('state-store', 'data', allow_duplicate=True),
    Input('login-button', 'n_clicks'),
    State('login-email', 'value'),
    State('login-password', 'value'),
    State('state-store', 'data'),
    prevent_initial_call=True
)
def handle_login(n_clicks, email, password, store_data):
    if not n_clicks:
        return dash.no_update, dash.no_update

    if not email or not password:
        return dbc.Alert("Please enter both Email and Password.", color="warning"), dash.no_update

    try:
        import sqlite3
        conn = sqlite3.connect('playdate.db')
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()

        # Database'den email ile kullanıcı ara
        cursor.execute("SELECT * FROM users WHERE LOWER(email) = LOWER(?)", (email.strip(),))
        user_row = cursor.fetchone()

        if not user_row:
            conn.close()
            print(f"❌ Email not found in database: {email}")
            return dbc.Alert(f"Email not found: {email}", color="danger"), dash.no_update

        # User data'yı dict'e çevir
        user_data = dict(user_row)

        # Şifre kontrolü
        stored_pass_raw = user_data.get('password')

        if pd.notna(stored_pass_raw):
            if isinstance(stored_pass_raw, float):
                stored_pass = str(int(stored_pass_raw))
            else:
                stored_pass = str(stored_pass_raw).strip()
        else:
            conn.close()
            return dbc.Alert("Password not set for this account.", color="danger"), dash.no_update

        input_pass = str(password).strip()

        print(f"🔑 Match check: stored='{stored_pass}' vs input='{input_pass}'")

        if stored_pass != input_pass:
            conn.close()
            return dbc.Alert("Incorrect password.", color="danger"), dash.no_update

        conn.close()

        # Login başarılı!
        store_data.update({
            'logged_in': True,
            'current_user': user_data,
            'current_page': 'home'
        })

        return dbc.Alert(f"Welcome back, {user_data.get('USER_FIRST_NAME')}!", color="success"), store_data

    except Exception as e:
        print(f"❌ Login error: {str(e)}")
        import traceback
        traceback.print_exc()
        return dbc.Alert(f"Login error: {str(e)}", color="danger"), dash.no_update


# 5. created to make sign up logic
# 5. Signup Logic - Save user data and proceed to pet registration
@app.callback(
    Output('signup-output', 'children'),
    Output('state-store', 'data', allow_duplicate=True),
    Input('signup-button', 'n_clicks'),
    State('signup-first-name', 'value'),
    State('signup-last-name', 'value'),
    State('signup-email', 'value'),
    State('signup-dob', 'value'),
    State('signup-gender', 'value'),
    State('signup-contact', 'value'),
    State('signup-location', 'value'),
    State('signup-education', 'value'),
    State('signup-diet', 'value'),
    State('signup-num-pets', 'value'),
    State('signup-first-time-owner', 'value'),
    State('signup-intro-essay', 'value'),
    State('signup-hide-name', 'value'),
    State('signup-password', 'value'),
    State('signup-password-confirm', 'value'),
    State('state-store', 'data'),
    prevent_initial_call=True
)
def handle_signup(n_clicks, first_name, last_name, email, dob, gender, contact, location,
                  education, diet, num_pets, first_time, intro_essay, hide_name,
                  password, password_confirm, store_data):
    """this function saves the info to CSV and Database"""
    if not n_clicks:
        return dash.no_update, dash.no_update

    # Validation: Check all required fields
    if not all([first_name, last_name, email, dob, contact, password]):
        return dbc.Alert("Please fill in all required fields (Name, Email, DOB, Contact, Password).",
                         color="warning"), dash.no_update

    # Validate dropdown selections
    if gender == "" or location == "" or education == "" or diet == "" or num_pets == "" or first_time == "" or hide_name == "":
        return dbc.Alert("Please select options from all dropdown menus.", color="warning"), dash.no_update

    # checks if the password and password confirmations are the same
    if password != password_confirm:
        return dbc.Alert("Passwords do not match!", color="danger"), dash.no_update

    # checks if the phone number is correct number of numbers
    if not contact or len(contact) != 10 or not contact.isdigit():
        return dbc.Alert("Phone number must be exactly 10 digits.", color="danger"), dash.no_update

    # checks the date of birth formating
    if not dob or len(str(dob)) != 8:
        return dbc.Alert("Date of Birth must be in YYYYMMDD format (e.g., 19900515).", color="danger"), dash.no_update

    # calculates essay words count
    if intro_essay:
        word_count = len(intro_essay.split())
        if word_count > 300:
            return dbc.Alert(f"Introduction essay is too long ({word_count} words). Please limit to 300 words.",
                             color="warning"), dash.no_update

    try:
        # Get next ID from CSV - FIXED PATH
        csv_path = os.path.join(os.getcwd(), 'USER-DATA.csv')
        if os.path.exists(csv_path):
            existing_df = pd.read_csv(csv_path)
            next_id = int(existing_df['S_NO'].max() + 1) if not existing_df.empty else 1
        else:
            next_id = 1

        # Create new user data
        new_user = {
            'S_NO': next_id,
            'USER_FIRST_NAME': first_name,
            'USER_LAST_NAME': last_name,
            'email': email,
            'password': password,
            'USER_DOB': dob,
            'USER_GENDER': gender,
            'USER_LOCATION': location,
            'USER_CONTACT': contact,
            'USER_EDU': education,
            'USER_DIET': diet,
            'NO_OF_PETS': num_pets,
            'FIRST_TIME_OWNER': first_time,
            'INTRO_ESSAY_1': intro_essay if intro_essay else '',
            'HIDE_MY_NAME': hide_name
        }

        # 1. Save to CSV
        new_df = pd.DataFrame([new_user])
        if os.path.exists(csv_path):
            new_df.to_csv(csv_path, mode='a', header=False, index=False)
        else:
            new_df.to_csv(csv_path, mode='w', header=True, index=False)

        print(f"✅ Saved user to CSV: {email}")

        # 2. Save to Database
        try:
            import sqlite3
            conn = sqlite3.connect('playdate.db')
            cursor = conn.cursor()

            # First, check what columns exist in the users table
            cursor.execute("PRAGMA table_info(users)")
            existing_columns = [row[1] for row in cursor.fetchall()]
            print(f"📋 Existing columns in users table: {existing_columns}")

            # Build dynamic INSERT based on existing columns
            columns_to_insert = []
            values_to_insert = []

            column_map = {
                'S_NO': next_id,
                'USER_FIRST_NAME': first_name,
                'USER_LAST_NAME': last_name,
                'email': email,
                'password': password,
                'USER_DOB': dob,
                'USER_GENDER': gender,
                'USER_LOCATION': location,
                'USER_CONTACT': contact,
                'USER_EDU': education,
                'USER_DIET': diet,
                'NO_OF_PETS': num_pets,
                'FIRST_TIME_OWNER': first_time,
                'INTRO_ESSAY_1': intro_essay or '',
                'HIDE_MY_NAME': hide_name
            }

            # Only insert columns that exist in the table
            for col, val in column_map.items():
                if col in existing_columns:
                    columns_to_insert.append(col)
                    values_to_insert.append(val)

            placeholders = ', '.join(['?' for _ in columns_to_insert])
            columns_str = ', '.join(columns_to_insert)

            query = f"INSERT INTO users ({columns_str}) VALUES ({placeholders})"
            print(f"📝 Executing: {query}")
            print(f"📝 Values: {values_to_insert}")

            cursor.execute(query, tuple(values_to_insert))
            conn.commit()
            conn.close()
            print(f"✅ Saved user to Database: {email}")
        except Exception as db_error:
            print(f"❌ Database save error: {db_error}")
            import traceback
            traceback.print_exc()
            # Continue anyway since CSV is saved

        store_data['temp_user_id'] = next_id
        store_data['temp_user_name'] = first_name
        store_data['current_page'] = 'pet-registration'

        return dash.no_update, store_data

    except Exception as e:
        return dbc.Alert(f"Error saving user data: {str(e)}", color="danger"), dash.no_update


# 5.5. this is made for saving pet data to CSV
# 5.5. Pet Registration Logic - Save pet data to CSV
@app.callback(
    Output('pet-registration-output', 'children'),
    Output('state-store', 'data', allow_duplicate=True),
    Input('pet-registration-button', 'n_clicks'),
    State('pet-name', 'value'),
    State('pet-age', 'value'),
    State('pet-gender', 'value'),
    State('pet-breed', 'value'),
    State('pet-color', 'value'),
    State('pet-behavior', 'value'),
    State('pet-size', 'value'),
    State('pet-health', 'value'),
    State('pet-fur-length', 'value'),
    State('pet-description', 'value'),
    State('state-store', 'data'),
    prevent_initial_call=True
)
def handle_pet_registration(n_clicks, pet_name, pet_age, pet_gender, pet_breed, pet_color,
                            pet_behavior, pet_size, pet_health, pet_fur, pet_desc, store_data):
    """Save pet data to PET-DATA.csv"""
    if not n_clicks:
        return dash.no_update, dash.no_update

    if not all([pet_name, pet_age, pet_breed, pet_color]):
        return dbc.Alert("Please fill in all required fields.", color="warning"), dash.no_update

    if pet_gender == "" or pet_behavior == "" or pet_size == "" or pet_health == "" or pet_fur == "":
        return dbc.Alert("Please select options from all dropdown menus.", color="warning"), dash.no_update

    try:
        user_id = store_data.get('temp_user_id')

        # this is made for create new pet data
        new_pet = {
            'S_NO': user_id,  # Same as user ID for linking
            'PET_NAME': pet_name,
            'PET_AGE': pet_age,
            'PET_GENDER': pet_gender,
            'PET_BREED': pet_breed,
            'PET_COLOR': pet_color,
            'PET_BEHAVIOUR': pet_behavior,
            'PET_SIZE': pet_size,
            'PET_HEALTH': pet_health,
            'FUR_LENGTH': pet_fur,
            'PET_DESCRIPTION': pet_desc if pet_desc else ''
        }

        # it is done for adding data to the csv - FIXED PATH
        csv_path_pet = os.path.join(os.getcwd(), 'PET-DATA.csv')
        new_df = pd.DataFrame([new_pet])
        if os.path.exists(csv_path_pet):
            new_df.to_csv(csv_path_pet, mode='a', header=False, index=False)
        else:
            new_df.to_csv(csv_path_pet, mode='w', header=True, index=False)

        # Clear temp data and redirect to login
        store_data.pop('temp_user_id', None)
        store_data.pop('temp_user_name', None)
        store_data['current_page'] = 'login'

        success_msg = dbc.Alert([
            html.H5("Registration Complete! 🎉", className="alert-heading"),
            html.P(f"Welcome! Your account and {pet_name}'s profile have been created."),
            html.Hr(),
            html.P("Redirecting to login page...", className="mb-0")
        ], color="success")

        return success_msg, store_data

    except Exception as e:
        return dbc.Alert(f"Error saving pet data: {str(e)}", color="danger"), dash.no_update


# 6. this is for content router
# 6. Main App Content Router
@app.callback(
    Output('app-content', 'children'),
    Input('state-store', 'data'),
    prevent_initial_call=True
)
def render_app_content(store_data):
    if not store_data['logged_in']:
        return html.Div()

    current_page = store_data.get('current_page', 'home')
    user = store_data['current_user']

    if current_page == 'home':
        return home_content(store_data)
    elif current_page == 'matches':
        return find_matches_content(user, store_data)
    elif current_page == 'favorites':
        return favorites_content(store_data)
    elif current_page == 'playdates':
        return playdates_content(store_data)
    elif current_page == 'locations':
        return locations_content(store_data)
    elif current_page == 'profile':
        return profile_content(user)
    else:
        return content_placeholder("Page Not Found")


# 7. Find Matches Logic
@app.callback(
    Output('matches-output', 'children'),
    Input('find-matches-button', 'n_clicks'),
    State('state-store', 'data'),
    State('filter-behavior', 'value'),
    State('filter-size', 'value'),
    State('filter-min-age', 'value'),
    State('filter-max-age', 'value'),
    State('filter-min-score', 'value'),  # 🔥 YENİ PARAMETRE
    prevent_initial_call=True
)
def update_matches(n_clicks, store_data, behavior, size, min_age, max_age, min_score):
    if n_clicks is None:
        return html.Div()

    user_id = store_data['current_user']['S_NO']
    user_pet = PET_MGR.get_user_pet(user_id)

    if not user_pet:
        return dbc.Alert("No pet found for your account.", color="warning")


    matches = PET_MGR.find_matches(
        user_pet=user_pet,
        behavior=behavior,
        size=size,
        age_min=float(min_age) if min_age is not None else None,
        age_max=float(max_age) if max_age is not None else None,
        min_score=int(min_score) if min_score is not None else 80
    )

    if not matches:
        score_text = f"score {min_score}+" if min_score else "your criteria"
        return dbc.Alert(f"No pets found matching {score_text}. Try adjusting your filters!", color="info")

    match_cards = []
    for i, match in enumerate(matches, 1):
        pet = match['pet']
        score = match['score']

        owner = USER_MGR.get_user(pet.s_no)
        owner_name = owner.get_display_name() if owner else "Unknown Owner"

        card = dbc.Card(dbc.CardBody([
            dbc.Row([
                dbc.Col(html.Div([
                    html.H5("🐕 {}".format(pet.name), className="card-title"),
                    html.P("Breed: {}".format(pet.breed)),
                    html.P("Age: {} years".format(pet.age)),
                ]), md=4),

                dbc.Col(html.Div([
                    html.P("Size: {}".format(pet.size)),
                    html.P("Behavior: {}".format(pet.behavior)),
                    html.P("Owner: {}".format(owner_name)),
                ]), md=4),

                dbc.Col(html.Div([
                    html.Div(f"{score}/100", className="match-score mb-2"),
                    dbc.Button("⭐ Favorite", id={'type': 'favorite-button', 'index': pet.s_no}, color="secondary",
                               outline=True, size="sm", className="me-2"),
                    dbc.Button("📅 Schedule", id={'type': 'schedule-button', 'index': pet.s_no}, color="secondary",
                               outline=True, size="sm"),
                ], className="d-flex flex-column align-items-end"), md=4, className="text-end"),
            ])
        ]), className="shadow-sm mb-3")
        match_cards.append(card)

    score_text = f" (Score {min_score}+)" if min_score else ""
    return html.Div([
        html.H3(f"🎉 Found {len(matches)} High-Quality Matches!{score_text}"),
        *match_cards
    ])

# 7.5 Locations Filter Callback
@app.callback(
    Output('locations-list-output', 'children'),
    Input('apply-location-filters', 'n_clicks'),
    State('filter-location-type', 'value'),
    State('filter-environment', 'value'),
    State('filter-zipcode', 'value'),
    prevent_initial_call=False
)
def filter_locations(n_clicks, location_type, environment, zipcode):
    """Filter and display locations based on user selection"""

    # Get all locations
    locations_data = LOC_MGR.get_all_locations_data()

    if not locations_data:
        return dbc.Alert("No locations available.", color="info")

    df = pd.DataFrame(locations_data)

    # 🔧 FIX: Clean ZIP_CODE - remove quotes if they exist
    if 'ZIP_CODE' in df.columns:
        df['ZIP_CODE'] = df['ZIP_CODE'].astype(str).str.replace('"', '').str.strip()

    # Apply filters
    filtered_df = df.copy()

    # Filter by location type
    if location_type and location_type != "all":
        type_map = {
            "dog_park": "DOG_PARK",
            "restaurant": "RESTAURANT",
            "groomer": "GROOMER",
            "walking_path": "WALKING_PATH",
            "cafe": "CAFE"
        }
        column = type_map.get(location_type)

        if column and column in filtered_df.columns:
            filtered_df[column] = filtered_df[column].fillna(0)
            filtered_df = filtered_df[filtered_df[column] == 1]
            print(f"✅ Filtered by {column}, remaining: {len(filtered_df)} locations")

    # Filter by environment
    if environment and environment != "all":
        env_column = "INDOOR" if environment == "indoor" else "OUTDOOR"

        if env_column in filtered_df.columns:
            filtered_df[env_column] = filtered_df[env_column].fillna(0)
            filtered_df = filtered_df[filtered_df[env_column] == 1]
            print(f"✅ Filtered by {env_column}, remaining: {len(filtered_df)} locations")

    # Filter by ZIP code
    if zipcode and zipcode.strip():
        if 'ZIP_CODE' in filtered_df.columns:
            zipcode_str = str(zipcode).strip()
            filtered_df = filtered_df[filtered_df['ZIP_CODE'].str.contains(zipcode_str, na=False, case=False)]
            print(f"✅ Filtered by ZIP {zipcode_str}, remaining: {len(filtered_df)} locations")

    if filtered_df.empty:
        return dbc.Alert("No locations match your filters. Try adjusting them!", color="warning")

    # Create location cards
    location_cards = []
    for idx, row in filtered_df.iterrows():
        # Get amenities
        amenities = []
        if row.get('DOG_PARK', 0) == 1:
            amenities.append("🏞️ Dog Park")
        if row.get('RESTAURANT', 0) == 1:
            amenities.append("🍽️ Restaurant")
        if row.get('GROOMER', 0) == 1:
            amenities.append("✂️ Groomer")
        if row.get('WALKING_PATH', 0) == 1:
            amenities.append("🚶 Walking Path")
        if row.get('CAFE', 0) == 1:
            amenities.append("☕ Cafe")

        # Environment badges
        env_badges = []
        if row.get('INDOOR', 0) == 1:
            env_badges.append(dbc.Badge("🏠 Indoor", color="info", className="me-2"))
        if row.get('OUTDOOR', 0) == 1:
            env_badges.append(dbc.Badge("🌳 Outdoor", color="success", className="me-2"))

        # 🔧 FIX: Clean ZIP_CODE display - no int() conversion needed
        zip_display = row.get('ZIP_CODE', 'N/A')
        if pd.notna(zip_display):
            zip_display = str(zip_display).strip()
        else:
            zip_display = 'N/A'

        card = dbc.Card(dbc.CardBody([
            dbc.Row([
                dbc.Col([
                    html.H5(row.get('NAME_LOC', 'Unknown Location'), className="card-title"),
                    html.P([
                        html.Strong("📍 Address: "),
                        row.get('ADDRESS', 'N/A')
                    ], className="mb-2"),
                    html.P([
                        html.Strong("📮 ZIP Code: "),
                        zip_display
                    ], className="mb-2"),
                ], md=6),
                dbc.Col([
                    html.Div([
                        html.Strong("Amenities:", className="d-block mb-2"),
                        html.Ul([html.Li(amenity) for amenity in amenities]) if amenities else html.P(
                            "No specific amenities listed", className="text-muted")
                    ]),
                    html.Div(env_badges, className="mt-2") if env_badges else html.P("Environment not specified",
                                                                                     className="text-muted small")
                ], md=6),
            ])
        ]), className="shadow-sm mb-3")

        location_cards.append(card)

    return html.Div([
        html.H4(f"📍 Found {len(filtered_df)} Location(s)", className="mb-3"),
        *location_cards
    ])


# 8. Favorite Button Handler
@app.callback(
    Output('state-store', 'data', allow_duplicate=True),
    Input({'type': 'favorite-button', 'index': dash.dependencies.ALL}, 'n_clicks'),
    State('state-store', 'data'),
    prevent_initial_call=True
)
def handle_favorite(n_clicks_list, store_data):
    """Add/remove pets from favorites"""
    ctx = callback_context
    if not ctx.triggered or not any(n_clicks_list):
        return dash.no_update

    # Get which button was clicked
    button_id = ctx.triggered[0]['prop_id'].split('.')[0]
    import json
    button_data = json.loads(button_id)
    pet_id = button_data['index']

    # Toggle favorite
    if 'favorites' not in store_data:
        store_data['favorites'] = []

    if pet_id in store_data['favorites']:
        store_data['favorites'].remove(pet_id)
        print(f"❌ Removed pet {pet_id} from favorites")
    else:
        store_data['favorites'].append(pet_id)
        print(f"⭐ Added pet {pet_id} to favorites")

    return store_data


# 9. Schedule Button Handler
@app.callback(
    Output('state-store', 'data', allow_duplicate=True),
    Input({'type': 'schedule-button', 'index': dash.dependencies.ALL}, 'n_clicks'),
    State('state-store', 'data'),
    prevent_initial_call=True
)
def handle_schedule(n_clicks_list, store_data):
    """Schedule a playdate"""
    ctx = callback_context
    if not ctx.triggered or not any(n_clicks_list):
        return dash.no_update

    # Get which button was clicked
    button_id = ctx.triggered[0]['prop_id'].split('.')[0]
    import json
    button_data = json.loads(button_id)
    pet_id = button_data['index']

    # Add to playdates
    if 'playdates' not in store_data:
        store_data['playdates'] = []

    # Check if already scheduled
    if pet_id not in store_data['playdates']:
        store_data['playdates'].append(pet_id)
        print(f"📅 Scheduled playdate with pet {pet_id}")

    return store_data


# 10. Dynamic Navlink Click Handler
@app.callback(
    Output('state-store', 'data', allow_duplicate=True),
    Input('hidden-link-click', 'children'),
    State('state-store', 'data'),
    prevent_initial_call=True
)
def handle_page_navigation(page, store_data):
    """it handles the navigation"""
    if page:
        store_data['current_page'] = page
    return store_data


# 11. Remove from Favorites
@app.callback(
    Output('state-store', 'data', allow_duplicate=True),
    Input({'type': 'remove-favorite', 'index': dash.dependencies.ALL}, 'n_clicks'),
    State('state-store', 'data'),
    prevent_initial_call=True
)
def remove_favorite(n_clicks_list, store_data):
    """Remove pet from favorites"""
    ctx = callback_context
    if not ctx.triggered or not any(n_clicks_list):
        return dash.no_update

    button_id = ctx.triggered[0]['prop_id'].split('.')[0]
    import json
    button_data = json.loads(button_id)
    pet_id = button_data['index']

    if 'favorites' in store_data and pet_id in store_data['favorites']:
        store_data['favorites'].remove(pet_id)
        print(f"❌ Removed pet {pet_id} from favorites")

    return store_data


# 12. Cancel Playdate
@app.callback(
    Output('state-store', 'data', allow_duplicate=True),
    Input({'type': 'cancel-playdate', 'index': dash.dependencies.ALL}, 'n_clicks'),
    State('state-store', 'data'),
    prevent_initial_call=True
)
def cancel_playdate(n_clicks_list, store_data):
    """Cancel a scheduled playdate"""
    ctx = callback_context
    if not ctx.triggered or not any(n_clicks_list):
        return dash.no_update

    button_id = ctx.triggered[0]['prop_id'].split('.')[0]
    import json
    button_data = json.loads(button_id)
    pet_id = button_data['index']

    if 'playdates' in store_data and pet_id in store_data['playdates']:
        store_data['playdates'].remove(pet_id)
        print(f"❌ Cancelled playdate with pet {pet_id}")

    return store_data


# 13. Schedule from Favorites
@app.callback(
    Output('state-store', 'data', allow_duplicate=True),
    Input({'type': 'schedule-from-fav', 'index': dash.dependencies.ALL}, 'n_clicks'),
    State('state-store', 'data'),
    prevent_initial_call=True
)
def schedule_from_favorites(n_clicks_list, store_data):
    """Schedule playdate from favorites page"""
    ctx = callback_context
    if not ctx.triggered or not any(n_clicks_list):
        return dash.no_update

    button_id = ctx.triggered[0]['prop_id'].split('.')[0]
    import json
    button_data = json.loads(button_id)
    pet_id = button_data['index']

    if 'playdates' not in store_data:
        store_data['playdates'] = []

    if pet_id not in store_data['playdates']:
        store_data['playdates'].append(pet_id)
        print(f"📅 Scheduled playdate with pet {pet_id} from favorites")

    return store_data


# Quick Action Buttons from Home Page
@app.callback(
    Output('state-store', 'data', allow_duplicate=True),
    Input('quick-action-matches', 'n_clicks'),
    Input('quick-action-locations', 'n_clicks'),
    State('state-store', 'data'),
    prevent_initial_call=True
)
def handle_quick_actions(matches_clicks, locations_clicks, store_data):
    """Handle quick action buttons from home page"""
    ctx = callback_context
    if not ctx.triggered:
        return dash.no_update

    button_id = ctx.triggered[0]['prop_id'].split('.')[0]

    if button_id == 'quick-action-matches':
        store_data['current_page'] = 'matches'
        print("🐕 Navigating to matches page")
    elif button_id == 'quick-action-locations':
        store_data['current_page'] = 'locations'
        print("📍 Navigating to locations page")

    return store_data

@app.callback(
    Output('hidden-link-click', 'children'),
    [Input(f'nav-{page}', 'n_clicks') for page in
     ['home', 'matches', 'favorites', 'playdates', 'locations', 'profile']],
    prevent_initial_call=True
)
def handle_nav_click(*args):
    ctx = callback_context
    if not ctx.triggered:
        return dash.no_update

    trigger_id = ctx.triggered[0]['prop_id'].split('.')[0]
    page_map = {'nav-home': 'home', 'nav-matches': 'matches', 'nav-favorites': 'favorites',
                'nav-playdates': 'playdates', 'nav-locations': 'locations', 'nav-profile': 'profile'}

    return page_map.get(trigger_id, dash.no_update)


if __name__ == '__main__':
    print("\nStarting Dash App with SQLite Backend on http://127.0.0.1:8050/")
    app.run(debug=True)
