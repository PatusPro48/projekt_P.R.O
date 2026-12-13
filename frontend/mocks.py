"""Ukázková data. Nahradí je odpovědi z backendu (viz api.py)."""
import config as C

LOGIN = {"access_token": "fake-token"}

USER = {"name": "Tomáš", "initials": "TK", "email": "tomas@example.com",
        "streak": 12, "workouts": 47, "points": 2315}

TODAY = {"title": "Horní tělo", "meta": "45 min • 6 cviků • střední", "progress": 0.65}

WEEK = [("Po", "done"), ("Út", "done"), ("St", "rest"), ("Čt", "done"),
        ("Pá", "done"), ("So", "rest"), ("Ne", "today")]

SESSIONS = [
    {"day": "Po", "title": "Nohy", "meta": "50 min • 7 cviků", "kind": "legs", "status": "done"},
    {"day": "Út", "title": "Běh 5 km", "meta": "30 min • kardio", "kind": "run", "status": "done"},
    {"day": "Čt", "title": "Záda a biceps", "meta": "45 min • 6 cviků", "kind": "upper", "status": "done"},
    {"day": "Pá", "title": "Core", "meta": "25 min • 5 cviků", "kind": "time", "status": "done"},
    {"day": "Ne", "title": "Horní tělo", "meta": "45 min • 6 cviků", "kind": "upper", "status": "planned"},
]

EXERCISES = [("Bench press", "4 × 8"), ("Přítahy jednoruč", "3 × 10"), ("Tlaky na ramena", "3 × 10"),
             ("Kliky", "3 × 15"), ("Triceps kladka", "3 × 12"), ("Plank", "3 × 45 s")]

CHALLENGES = [
    {"title": "100 kliků denně", "subtitle": "S 5 kamarády", "kind": "push",
     "color": C.PRIMARY, "progress": 0.72, "days_left": 4},
    {"title": "50 km běhu", "subtitle": "Prosincová výzva", "kind": "run",
     "color": C.STREAK, "progress": 0.38, "days_left": 19},
    {"title": "Plank 5 minut", "subtitle": "Jen ty", "kind": "time",
     "color": C.TEAL, "progress": 0.9, "days_left": 2},
]

LEADERBOARD = [("1", "Lucie", "LN", 2480, False), ("2", "Tomáš (ty)", "TK", 2315, True),
               ("3", "Martin", "MB", 2090, False), ("4", "Eliška", "EV", 1870, False),
               ("5", "Jakub", "JH", 1640, False)]