import httpx
import state, mocks
from config import API_URL, USE_MOCKS
import config as C
import mocks

def login(email, password):
    if USE_MOCKS:
        return mocks.LOGIN
    r = httpx.post(f"{API_URL}/auth/login",
                   json={"email": email, "password": password}, timeout=60)
    r.raise_for_status()
    return r.json()

def _real(name):
    raise NotImplementedError(f"API '{name}' zatím není napojeno na backend ({C.API_URL})")

def login(email: str, password: str) -> dict:
    return mocks.USER if C.USE_MOCKS else _real("login")

def get_today() -> dict:
    return mocks.TODAY if C.USE_MOCKS else _real("today")

def get_week() -> list:
    return mocks.WEEK if C.USE_MOCKS else _real("week")

def get_sessions() -> list:
    return mocks.SESSIONS if C.USE_MOCKS else _real("sessions")

def get_exercises() -> list:
    return mocks.EXERCISES if C.USE_MOCKS else _real("exercises")

def get_challenges() -> list:
    return mocks.CHALLENGES if C.USE_MOCKS else _real("challenges")

def get_leaderboard() -> list:
    return mocks.LEADERBOARD if C.USE_MOCKS else _real("leaderboard")



def get_profile() -> dict:
    return mocks.PROFILE if C.USE_MOCKS else _real("profile")

def update_profile(**fields) -> dict:
    if C.USE_MOCKS:
        mocks.PROFILE.update(fields)
        return mocks.PROFILE
    return _real("update_profile")

def get_activity() -> list:
    return mocks.ACTIVITY if C.USE_MOCKS else _real("activity")

def get_achievements() -> list:
    return mocks.ACHIEVEMENTS if C.USE_MOCKS else _real("achievements")

def get_exercise_levels() -> dict:
    return mocks.EXERCISE_LEVELS if C.USE_MOCKS else _real("exercise_levels")