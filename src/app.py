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

#  DASH APPLICATION SETUP 

app = dash.Dash(__name__, external_stylesheets=[dbc.themes.CERULEAN])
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


#  PAGE LAYOUTS 

#  Authentication Layouts (Login/Signup) 

def login_layout():
    return dbc.Container([
        html.H1("🐾 Pawsome Playdates", className="main-header"),
        html.H3("Welcome Back! 🐕", className="mb-4 text-center"),
        dbc.Row(dbc.Col(dbc.Card(dbc.CardBody([
            html.H4("Login", className="card-title"),
            dbc.Input(id="login-user-id", type="number", placeholder="User ID (e.g., 1)", className="mb-3", min=1, max=1000),
            dbc.Input(id="login-password", type="password", placeholder="Password (ignored)", className="mb-3"),
            dbc.Button("Login", id="login-button", color="primary", className="w-100 mb-3"),
            html.Div(id="login-output", className="text-center mb-2"),
            html.Hr(),
            dbc.Button("Don't have an account? Sign Up", id="goto-signup-button", color="secondary", outline=True, className="w-100"),
        ]), className="p-4"), width=6, lg=4, className="mx-auto"))
    ], className="mt-5")


#  Main App Layout Shell 

def create_main_layout(user_data: Dict[str, Any], current_page: str):
    """Generates the main authenticated app layout with sidebar and content."""
    sidebar = dbc.Col([
        html.H3(f"Welcome, {user_data.get('USER_FIRST_NAME', 'User')}! 👋", className="mt-3"),
        html.P(f"📍 {user_data.get('USER_LOCATION', 'N/A')}", className="text-muted"),
        html.Hr(),
        dbc.Nav([
            dbc.NavLink("🏠 Home", href="/", active=(current_page == 'home'), id="nav-home", n_clicks=0),
            dbc.NavLink("🐕 Find Matches", href="/matches", active=(current_page == 'matches'), id="nav-matches", n_clicks=0),
            dbc.NavLink("⭐ Favorites", href="/favorites", active=(current_page == 'favorites'), id="nav-favorites", n_clicks=0),
            dbc.NavLink("📅 My Playdates", href="/playdates", active=(current_page == 'playdates'), id="nav-playdates", n_clicks=0),
            dbc.NavLink("📍 Locations", href="/locations", active=(current_page == 'locations'), id="nav-locations", n_clicks=0),
            dbc.NavLink("👤 Profile", href="/profile", active=(current_page == 'profile'), id="nav-profile", n_clicks=0),
        ], vertical=True, pills=True, className="mb-4"),
        html.Hr(),
        dbc.Button("Logout", id="logout-button", color="danger", className="w-100"),
    ], width=2, className="bg-light sidebar-sticky p-3", style={'minHeight': '100vh'})

    content = dbc.Col(id='app-content', width=10, className="p-4")
    hidden_link_click = html.Div(id='hidden-link-click', style={'display': 'none'})

    return dbc.Row([sidebar, content, hidden_link_click], className="g-0")


#  Content Page Implementations 

def find_matches_content(user_data: Dict[str, Any], store_data: Dict[str, Any]):
    """Find matches page layout, pulling live user pet data."""
    user_id = user_data['S_NO']
    user_pet = PET_MGR.get_user_pet(user_id)
    
    if user_pet is None:
        return dbc.Alert("No pet found for your account (ID: {}). Please register a pet!".format(user_id), color="warning")
        
    pet_info_card = dbc.Card(dbc.CardBody([
        html.H5("🐾 Your Pet: {}".format(user_pet.name), className="card-title"),
        html.P("Breed: {}".format(user_pet.breed)),
        html.P("Age: {} years".format(user_pet.age)),
        html.P("Size: {}".format(user_pet.size)),
        html.P("Behavior: {}".format(user_pet.behavior)),
    ]), color="info", outline=True, className="mb-4")

    # Filter section
    filter_section = html.Div([
        html.H3("🎛️ Advanced Filters"),
        dbc.Row([
            dbc.Col(dcc.Dropdown(id="filter-behavior", options=["All", "Friendly", "Not Friendly"], value="All", placeholder="Behavior"), md=3),
            dbc.Col(dcc.Dropdown(id="filter-size", options=["All", "small", "medium", "large"], value="All", placeholder="Size"), md=3),
            dbc.Col(dbc.Input(id="filter-min-age", type="number", value=0.0, min=0.0, max=15.0, placeholder="Min Age"), md=3),
            dbc.Col(dbc.Input(id="filter-max-age", type="number", value=15.0, min=0.0, max=15.0, placeholder="Max Age"), md=3),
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
    # Get raw data for statistics (efficiently loaded once)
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
        dbc.Col(dbc.Card(dbc.CardBody([html.H5("Friendly Pets"), html.H2(friendly_pets)]), color="success", outline=True), md=3),
        dbc.Col(dbc.Card(dbc.CardBody([html.H5("Dog Parks"), html.H2(dog_parks)]), color="warning", outline=True), md=3),
        dbc.Col(dbc.Card(dbc.CardBody([html.H5("My Favorites"), html.H2(my_favorites)]), color="danger", outline=True), md=3),
    ], className="mb-4")
    
    return html.Div([html.H1("🐾 Dashboard", className="main-header"), stats_cards, html.P("... Charts and Quick Actions Go Here ...")])

def content_placeholder(title: str):
    return html.Div([html.H1(title, className="main-header"), dbc.Alert(f"Content for {title} page is implemented in the router but the detailed layout is a placeholder.", color="warning")])


#  MAIN LAYOUT AND ROUTING 

app.layout = html.Div([
    dcc.Store(id='state-store', data={'logged_in': False, 'current_user': None, 'favorites': [], 'playdates': [], 'current_page': 'login'}),
    html.Style(CUSTOM_CSS),
    dbc.Container(id='page-content', fluid=True)
])


#  CALL BACKS (INTERACTIVITY) 

# Router Callback (Handles page changes based on login state)
@app.callback(
    Output('page-content', 'children'),
    Output('state-store', 'data', allow_duplicate=True),
    [
        Input('state-store', 'data'),
        Input('logout-button', 'n_clicks'),
        Input('goto-signup-button', 'n_clicks'),
        Input('goto-login-button', 'n_clicks'),
        Input('hidden-link-click', 'children'),
    ],
    prevent_initial_call=True
)
def router(store_data, logout_n, signup_n, login_n, link_click):
    ctx = callback_context
    if not ctx.triggered:
        return login_layout(), store_data

    trigger_id = ctx.triggered[0]['prop_id'].split('.')[0]
    
    if trigger_id == 'logout-button':
        store_data.update({'logged_in': False, 'current_user': None, 'current_page': 'login'})
    elif trigger_id == 'goto-signup-button':
        store_data['current_page'] = 'signup'
    elif trigger_id == 'goto-login-button':
        store_data['current_page'] = 'login'
    elif trigger_id == 'hidden-link-click' and link_click:
         store_data['current_page'] = link_click
        
    if not store_data['logged_in']:
        if store_data['current_page'] == 'signup':
            return content_placeholder("Signup"), store_data
        else:
            return login_layout(), store_data
    else:
        layout = create_main_layout(store_data['current_user'], store_data['current_page'])
        return layout, store_data


#  Login Logic
@app.callback(
    Output('login-output', 'children'),
    Output('state-store', 'data', allow_duplicate=True),
    Input('login-button', 'n_clicks'),
    State('login-user-id', 'value'),
    State('login-password', 'value'),
    State('state-store', 'data'),
    prevent_initial_call=True
)
def handle_login(n_clicks, user_id, password, store_data):
    if not n_clicks:
        return dash.no_update, dash.no_update

    user = USER_MGR.get_user(user_id)
    
    if user:
        user_data = user.to_dict()
        store_data.update({
            'logged_in': True,
            'current_user': user_data,
            'current_page': 'home'
        })
        return dbc.Alert(f"Welcome back, {user_data.get('USER_FIRST_NAME')}!", color="success"), store_data
    else:
        return dbc.Alert("Invalid User ID or credentials.", color="danger"), store_data


#  Main App Content Router
@app.callback(
    Output('app-content', 'children'),
    [Input('state-store', 'data')],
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
        return content_placeholder("⭐ My Favorites")
    elif current_page == 'playdates':
        return content_placeholder("📅 My Playdates")
    elif current_page == 'locations':
        return content_placeholder("📍 Pet-Friendly Locations")
    elif current_page == 'profile':
        return content_placeholder("👤 My Profile")
    else:
        return content_placeholder("Page Not Found")

#  Find Matches Logic (The Core Logic Callback)
@app.callback(
    Output('matches-output', 'children'),
    Input('find-matches-button', 'n_clicks'),
    State('state-store', 'data'),
    State('filter-behavior', 'value'),
    State('filter-size', 'value'),
    State('filter-min-age', 'value'),
    State('filter-max-age', 'value'),
    prevent_initial_call=True
)
def update_matches(n_clicks, store_data, behavior, size, min_age, max_age):
    if n_clicks is None:
        return html.Div()

    user_id = store_data['current_user']['S_NO']
    user_pet = PET_MGR.get_user_pet(user_id)

    if not user_pet:
        return dbc.Alert("No pet found for your account.", color="warning")

    # Call the database-backed match function
    matches = PET_MGR.find_matches(
        user_pet=user_pet,
        behavior=behavior,
        size=size,
        age_min=float(min_age) if min_age is not None else None,
        age_max=float(max_age) if max_age is not None else None
    )

    if not matches:
        return dbc.Alert("No pets found matching your criteria!", color="info")

    match_cards = []
    for i, match in enumerate(matches, 1):
        pet = match['pet']
        score = match['score']
        
        # Get owner info for display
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
                    dbc.Button("⭐ Favorite", id={'type': 'favorite-button', 'index': pet.s_no}, color="secondary", outline=True, size="sm", className="me-2"),
                    dbc.Button("📅 Schedule", id={'type': 'schedule-button', 'index': pet.s_no}, color="secondary", outline=True, size="sm"),
                ], className="d-flex flex-column align-items-end"), md=4, className="text-end"),
            ])
        ]), className="shadow-sm mb-3")
        match_cards.append(card)

    return html.Div([
        html.H3("🎉 Found {} Matches!".format(len(matches))),
        *match_cards
    ])

# Dynamic NavLink Click Handler
@app.callback(
    Output('hidden-link-click', 'children'),
    [Input(f'nav-{page}', 'n_clicks') for page in ['home', 'matches', 'favorites', 'playdates', 'locations', 'profile']],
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

# RUN THE APP 

if __name__ == '__main__':
    print("\nStarting Dash App with SQLite Backend on http://127.0.0.1:8050/")
    app.run_server(debug=True)
