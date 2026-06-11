import os
from dotenv import load_dotenv

load_dotenv()

class Environment:
    # TAMA: Ginawa nating IPv4 loopback address para iwas ECONNREFUSED
    API_URL = "http://127.0.0.1:3000"
    BASE_URL = "http://127.0.0.1:3000"