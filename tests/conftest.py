import pytest
from playwright.sync_api import Playwright
from config.environment import Environment

@pytest.fixture(scope="session")
def api_auth_state(playwright: Playwright):
    """Bypassed since the Streamlit app doesn't have a backend auth API"""
    # Gagawa lang tayo ng empty or dummy auth file para hindi mag-error ang ibang fixtures
    import json
    import os
    
    os.makedirs("config", exist_ok=True)
    with open("config/auth_state.json", "w") as f:
        json.dump({"cookies": [], "origins": []}, f)
        
    return "config/auth_state.json"

@pytest.fixture
def authenticated_page(playwright: Playwright, api_auth_state):
    """Dahil walang auth, diretso bukas lang ng page"""
    browser = playwright.chromium.launch(headless=True)
    context = browser.new_context() # Tinanggal muna natin ang storage_state restriction
    page = context.new_page()
    yield page
    browser.close()