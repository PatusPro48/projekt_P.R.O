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
    {"id": "pushups", "title": "100 kliků denně", "subtitle": "S 5 kamarády", "kind": "push",
     "color": C.PRIMARY, "joined": True, "goal_value": 3100, "my_value": 2232, "unit": "kliků",
     "time_label": "zbývají 4 dny", "period": "1.–31. 12.", "participants": 6,
     "description": "Každý den udělej 100 kliků, klidně na víc sérií. Kdo za měsíc nasbírá nejvíc, vyhrává.",
     "rules": ["Kliky se počítají po sériích, zapisuj je v záložce Záznam.",
               "Zpětně lze zapsat nejvýš 2 dny.", "Vyhrává nejvyšší celkový počet."]},
    {"id": "run50", "title": "50 km běhu", "subtitle": "Prosincová výzva", "kind": "run",
     "color": C.STREAK, "joined": True, "goal_value": 50, "my_value": 19, "unit": "km",
     "time_label": "zbývá 19 dní", "period": "1.–31. 12.", "participants": 4,
     "description": "Naběhej za prosinec 50 km. Tempo je jedno, počítá se jen vzdálenost.",
     "rules": ["Počítá se běh venku i na pásu.", "Do cíle se sčítají všechny běhy v období."]},
    {"id": "plank", "title": "Plank 5 minut", "subtitle": "Jen ty", "kind": "time",
     "color": C.TEAL, "joined": True, "goal_value": 5, "my_value": 4.5, "unit": "min",
     "time_label": "zbývají 2 dny", "period": "10.–19. 12.", "participants": 1,
     "description": "Dostaň se na 5 minut planku v jednom kuse.",
     "rules": ["Čas se měří v jedné sérii bez pauzy."]},
    {"id": "steps", "title": "10 000 kroků denně", "subtitle": "Týdenní výzva", "kind": "legs",
     "color": "#8B5CF6", "joined": False, "goal_value": 70000, "my_value": 0, "unit": "kroků",
     "time_label": "začíná 21. 12.", "period": "21.–27. 12.", "participants": 14,
     "description": "Týden chůze. Splň 10 000 kroků každý den a nasbírej 70 000.",
     "rules": ["Kroky se přebírají z telefonu nebo hodinek.", "Vyhrává nejvyšší celkový počet."]},
    {"id": "squats", "title": "30 dní dřepů", "subtitle": "Nový rok, nové nohy", "kind": "legs",
     "color": "#0EA5E9", "joined": False, "goal_value": 1500, "my_value": 0, "unit": "dřepů",
     "time_label": "začíná 1. 1.", "period": "1.–30. 1.", "participants": 9,
     "description": "Každý den 50 dřepů. Za 30 dní to dá 1 500.",
     "rules": ["Dřepy stačí s vlastní vahou.", "Zapisuj je v záložce Záznam."]},
]
for _c in CHALLENGES:
    _c["progress"] = round(_c["my_value"] / _c["goal_value"], 2)

# žebříčky jednotlivých challenge: (pořadí, jméno, iniciály, hodnota, jsem to já)
CHALLENGE_BOARDS = {
    "pushups": [("1", "Lucie", "LN", 2480, False), ("2", "Tomáš (ty)", "TK", 2232, True),
                ("3", "Martin", "MB", 2100, False), ("4", "Eliška", "EV", 1850, False),
                ("5", "Jakub", "JH", 1500, False), ("6", "Petra", "PS", 1210, False)],
    "run50": [("1", "Martin", "MB", 31, False), ("2", "Lucie", "LN", 26.5, False),
              ("3", "Tomáš (ty)", "TK", 19, True), ("4", "Eliška", "EV", 14, False)],
    "plank": [("1", "Tomáš (ty)", "TK", 4.5, True)],
    "steps": [], "squats": [],
}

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

CHALLENGE_TYPES = [("Kliky", "push", "kliků"), ("Běh", "run", "km"), ("Plank", "time", "min"),
                   ("Chůze", "legs", "kroků"), ("Dřepy", "legs", "dřepů")]

KIND_COLORS = {"push": C.PRIMARY, "run": C.STREAK, "time": C.TEAL, "legs": "#8B5CF6"}

FRIENDS = [("Lucie", "LN"), ("Martin", "MB"), ("Eliška", "EV"), ("Jakub", "JH"), ("Petra", "PS")]