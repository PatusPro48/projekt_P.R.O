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

PROFILE = {
    **USER,
    "name": "Tomáš Kovář", "handle": "@tomas.k",
    "bio": "Běhám, zvedám a snažím se porazit Lucii v žebříčku.",
    "friends": 12, "joined": "ve cvičení od září 2026",
}

ACTIVITY = [("Po", 50), ("Út", 30), ("St", 0), ("Čt", 45), ("Pá", 25), ("So", 0), ("Ne", 0)]

ACHIEVEMENTS = [
    {"title": "Série 7 dní", "desc": "7 dní cvičení v řadě", "kind": "streak", "unlocked": True},
    {"title": "První 5 km", "desc": "Uběhni 5 km v jednom tréninku", "kind": "run", "unlocked": True},
    {"title": "Tým", "desc": "Přidej 5 kamarádů", "kind": "social", "unlocked": True},
    {"title": "Vítěz týdne", "desc": "Skonči první v žebříčku", "kind": "trophy", "unlocked": False},
    {"title": "Ranní ptáče", "desc": "10 tréninků před 8:00", "kind": "early", "unlocked": False},
    {"title": "Železo", "desc": "50 silových tréninků", "kind": "weights", "unlocked": False},
]

EXERCISE_LEVELS = {
    "Bench press": {"level": 5, "title": "Pokročilý", "progress": 0.62,
                    "best": "80 kg × 5", "next": "85 kg × 5"},
    "Dřep": {"level": 4, "title": "Středně pokročilý", "progress": 0.35,
             "best": "100 kg × 5", "next": "110 kg × 5"},
    "Mrtvý tah": {"level": 6, "title": "Pokročilý", "progress": 0.8,
                  "best": "140 kg × 3", "next": "150 kg × 3"},
    "Kliky": {"level": 7, "title": "Expert", "progress": 0.2,
              "best": "42 opakování", "next": "50 opakování"},
    "Plank": {"level": 3, "title": "Začátečník", "progress": 0.5,
              "best": "2:10 min", "next": "3:00 min"},
}