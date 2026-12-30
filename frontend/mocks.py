"""Ukázková data. Nahradí je odpovědi z backendu (viz api.py)."""
import config as C

LOGIN = {"access_token": "fake-token"}

USER = {"name": "Tomáš", "initials": "TK", "email": "tomas@example.com",
        "streak": 12, "workouts": 47, "points": 2315, "avatar": None}

TODAY = {"title": "Horní tělo", "meta": "45 min • 6 cviků • střední", "progress": 0.65}

WEEK = [("Po", "done"), ("Út", "done"), ("St", "rest"), ("Čt", "done"),
        ("Pá", "done"), ("So", "rest"), ("Ne", "today")]

EXERCISES = [("Bench press", "4 × 8"), ("Přítahy jednoruč", "3 × 10"), ("Tlaky na ramena", "3 × 10"),
             ("Kliky", "3 × 15"), ("Triceps kladka", "3 × 12"), ("Plank", "3 × 45 s")]

SESSIONS = [
    {
        "id": "s1", "day": "Po", "title": "Nohy", "meta": "50 min • 7 cviků",
        "kind": "legs", "status": "done", "duration": 50, "difficulty": "Těžká",
        "exercises": [
            ("Dřep", "4 × 8"), ("Rumunský mrtvý tah", "3 × 10"), ("Výpady", "3 × 12"),
            ("Leg press", "3 × 12"), ("Zakopávání", "3 × 12"), ("Předkopávání", "3 × 12"),
            ("Výpony na lýtka", "4 × 15"),
        ],
        "note": "Hlídat hloubku dřepů.",
    },
    {
        "id": "s2", "day": "Út", "title": "Běh 5 km", "meta": "30 min • kardio",
        "kind": "run", "status": "done", "duration": 30, "difficulty": "Střední",
        "exercises": [],
        "note": "Lehké rovnoměrné tempo venku.",
    },
    {
        "id": "s3", "day": "Čt", "title": "Záda a biceps", "meta": "45 min • 6 cviků",
        "kind": "upper", "status": "done", "duration": 45, "difficulty": "Střední",
        "exercises": [
            ("Shyby", "4 × 8"), ("Přítahy činky v předklonu", "4 × 10"),
            ("Stahování kladky", "3 × 12"), ("Přítahy spodní kladky", "3 × 12"),
            ("Bicepsový zdvih", "3 × 12"), ("Kladivový zdvih", "3 × 12"),
        ],
        "note": "",
    },
    {
        "id": "s4", "day": "Pá", "title": "Core", "meta": "25 min • 5 cviků",
        "kind": "time", "status": "done", "duration": 25, "difficulty": "Lehká",
        "exercises": [
            ("Plank", "3 × 45 s"), ("Boční plank", "3 × 30 s"),
            ("Dead bug", "3 × 12"), ("Russian twist", "3 × 20"),
            ("Přednožování", "3 × 12"),
        ],
        "note": "Pauza 30 sekund mezi sériemi.",
    },
    {
        "id": "s5", "day": "Ne", "title": "Horní tělo", "meta": "45 min • 6 cviků",
        "kind": "upper", "status": "planned", "duration": 45, "difficulty": "Střední",
        "exercises": list(EXERCISES),
        "note": "",
    },
]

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

EXERCISE_LEADERBOARDS = {
    "Celkem (týden)": {
        "unit": "b.",
        "rows": LEADERBOARD,
    },
    "Bench press": {
        "unit": "kg",
        "rows": [
            ("1", "Martin", "MB", 95, False),
            ("2", "Jakub", "JH", 85, False),
            ("3", "Tomáš (ty)", "TK", 80, True),
            ("4", "Lucie", "LN", 55, False),
            ("5", "Eliška", "EV", 45, False),
        ],
    },
    "Dřep": {
        "unit": "kg",
        "rows": [
            ("1", "Martin", "MB", 120, False),
            ("2", "Tomáš (ty)", "TK", 100, True),
            ("3", "Jakub", "JH", 95, False),
            ("4", "Lucie", "LN", 80, False),
            ("5", "Eliška", "EV", 70, False),
        ],
    },
    "Mrtvý tah": {
        "unit": "kg",
        "rows": [
            ("1", "Tomáš (ty)", "TK", 140, True),
            ("2", "Martin", "MB", 135, False),
            ("3", "Jakub", "JH", 120, False),
            ("4", "Lucie", "LN", 95, False),
            ("5", "Eliška", "EV", 85, False),
        ],
    },
    "Kliky": {
        "unit": "opak.",
        "rows": [
            ("1", "Lucie", "LN", 48, False),
            ("2", "Tomáš (ty)", "TK", 42, True),
            ("3", "Martin", "MB", 38, False),
            ("4", "Eliška", "EV", 32, False),
            ("5", "Jakub", "JH", 28, False),
        ],
    },
    "Plank": {
        "unit": "s",
        "rows": [
            ("1", "Eliška", "EV", 185, False),
            ("2", "Lucie", "LN", 160, False),
            ("3", "Tomáš (ty)", "TK", 130, True),
            ("4", "Martin", "MB", 115, False),
            ("5", "Jakub", "JH", 95, False),
        ],
    },
}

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

USERS = {
    "LN": {
        "name": "Lucie Nováková", "initials": "LN", "handle": "@lucie.n",
        "bio": "Ranní běhy, silový trénink a zdravé soupeření.",
        "joined": "ve cvičení od května 2026", "friends": 18,
        "streak": 19, "workouts": 64, "points": 2480, "avatar": None,
        "activity": [("Po", 45), ("Út", 50), ("St", 30), ("Čt", 40), ("Pá", 35), ("So", 25), ("Ne", 0)],
        "achievements": [
            {"title": "Série 7 dní", "desc": "7 dní cvičení v řadě", "kind": "streak", "unlocked": True},
            {"title": "První 5 km", "desc": "Uběhni 5 km v jednom tréninku", "kind": "run", "unlocked": True},
            {"title": "Tým", "desc": "Přidej 5 kamarádů", "kind": "social", "unlocked": True},
            {"title": "Vítěz týdne", "desc": "Skonči první v žebříčku", "kind": "trophy", "unlocked": True},
            {"title": "Ranní ptáče", "desc": "10 tréninků před 8:00", "kind": "early", "unlocked": True},
            {"title": "Železo", "desc": "50 silových tréninků", "kind": "weights", "unlocked": False},
        ],
        "exercise_levels": {
            "Bench press": {"level": 4, "title": "Středně pokročilý", "progress": 0.72,
                            "best": "55 kg × 5", "next": "60 kg × 5"},
            "Dřep": {"level": 5, "title": "Pokročilý", "progress": 0.54,
                     "best": "80 kg × 5", "next": "85 kg × 5"},
            "Mrtvý tah": {"level": 5, "title": "Pokročilý", "progress": 0.48,
                          "best": "95 kg × 3", "next": "105 kg × 3"},
            "Kliky": {"level": 8, "title": "Expert", "progress": 0.6,
                      "best": "48 opakování", "next": "55 opakování"},
            "Plank": {"level": 5, "title": "Pokročilý", "progress": 0.67,
                      "best": "2:40 min", "next": "3:00 min"},
        },
    },
    "MB": {
        "name": "Martin Beneš", "initials": "MB", "handle": "@martin.b",
        "bio": "Miluju těžké dřepy, bench a dlouhé výběhy o víkendu.",
        "joined": "ve cvičení od března 2026", "friends": 14,
        "streak": 8, "workouts": 58, "points": 2090, "avatar": None,
        "activity": [("Po", 60), ("Út", 0), ("St", 55), ("Čt", 45), ("Pá", 0), ("So", 50), ("Ne", 0)],
        "achievements": [
            {"title": "Série 7 dní", "desc": "7 dní cvičení v řadě", "kind": "streak", "unlocked": True},
            {"title": "První 5 km", "desc": "Uběhni 5 km v jednom tréninku", "kind": "run", "unlocked": True},
            {"title": "Tým", "desc": "Přidej 5 kamarádů", "kind": "social", "unlocked": True},
            {"title": "Vítěz týdne", "desc": "Skonči první v žebříčku", "kind": "trophy", "unlocked": False},
            {"title": "Ranní ptáče", "desc": "10 tréninků před 8:00", "kind": "early", "unlocked": False},
            {"title": "Železo", "desc": "50 silových tréninků", "kind": "weights", "unlocked": True},
        ],
        "exercise_levels": {
            "Bench press": {"level": 7, "title": "Expert", "progress": 0.5,
                            "best": "95 kg × 3", "next": "100 kg × 3"},
            "Dřep": {"level": 6, "title": "Pokročilý", "progress": 0.85,
                     "best": "120 kg × 3", "next": "125 kg × 3"},
            "Mrtvý tah": {"level": 6, "title": "Pokročilý", "progress": 0.7,
                          "best": "135 kg × 3", "next": "145 kg × 3"},
            "Kliky": {"level": 6, "title": "Pokročilý", "progress": 0.4,
                      "best": "38 opakování", "next": "45 opakování"},
            "Plank": {"level": 3, "title": "Začátečník", "progress": 0.45,
                      "best": "1:55 min", "next": "2:30 min"},
        },
    },
    "EV": {
        "name": "Eliška Veselá", "initials": "EV", "handle": "@eliska.v",
        "bio": "Core, planky, mobilita a konzistence každý den.",
        "joined": "ve cvičení od srpna 2026", "friends": 9,
        "streak": 15, "workouts": 39, "points": 1870, "avatar": None,
        "activity": [("Po", 30), ("Út", 35), ("St", 25), ("Čt", 0), ("Pá", 40), ("So", 30), ("Ne", 0)],
        "achievements": [
            {"title": "Série 7 dní", "desc": "7 dní cvičení v řadě", "kind": "streak", "unlocked": True},
            {"title": "První 5 km", "desc": "Uběhni 5 km v jednom tréninku", "kind": "run", "unlocked": True},
            {"title": "Tým", "desc": "Přidej 5 kamarádů", "kind": "social", "unlocked": True},
            {"title": "Vítěz týdne", "desc": "Skonči první v žebříčku", "kind": "trophy", "unlocked": False},
            {"title": "Ranní ptáče", "desc": "10 tréninků před 8:00", "kind": "early", "unlocked": True},
            {"title": "Železo", "desc": "50 silových tréninků", "kind": "weights", "unlocked": False},
        ],
        "exercise_levels": {
            "Bench press": {"level": 3, "title": "Začátečník", "progress": 0.55,
                            "best": "45 kg × 5", "next": "50 kg × 5"},
            "Dřep": {"level": 4, "title": "Středně pokročilý", "progress": 0.4,
                     "best": "70 kg × 5", "next": "75 kg × 5"},
            "Mrtvý tah": {"level": 4, "title": "Středně pokročilý", "progress": 0.5,
                          "best": "85 kg × 3", "next": "90 kg × 3"},
            "Kliky": {"level": 5, "title": "Pokročilý", "progress": 0.35,
                      "best": "32 opakování", "next": "40 opakování"},
            "Plank": {"level": 7, "title": "Expert", "progress": 0.85,
                      "best": "3:05 min", "next": "3:30 min"},
        },
    },
    "JH": {
        "name": "Jakub Horák", "initials": "JH", "handle": "@jakub.h",
        "bio": "Zpátky ve formě po pauze. Krok za krokem.",
        "joined": "ve cvičení od října 2026", "friends": 7,
        "streak": 4, "workouts": 28, "points": 1640, "avatar": None,
        "activity": [("Po", 40), ("Út", 0), ("St", 45), ("Čt", 0), ("Pá", 35), ("So", 20), ("Ne", 0)],
        "achievements": [
            {"title": "Série 7 dní", "desc": "7 dní cvičení v řadě", "kind": "streak", "unlocked": False},
            {"title": "První 5 km", "desc": "Uběhni 5 km v jednom tréninku", "kind": "run", "unlocked": True},
            {"title": "Tým", "desc": "Přidej 5 kamarádů", "kind": "social", "unlocked": True},
            {"title": "Vítěz týdne", "desc": "Skonči první v žebříčku", "kind": "trophy", "unlocked": False},
            {"title": "Ranní ptáče", "desc": "10 tréninků před 8:00", "kind": "early", "unlocked": False},
            {"title": "Železo", "desc": "50 silových tréninků", "kind": "weights", "unlocked": False},
        ],
        "exercise_levels": {
            "Bench press": {"level": 6, "title": "Pokročilý", "progress": 0.45,
                            "best": "85 kg × 3", "next": "90 kg × 3"},
            "Dřep": {"level": 5, "title": "Pokročilý", "progress": 0.3,
                     "best": "95 kg × 5", "next": "105 kg × 5"},
            "Mrtvý tah": {"level": 5, "title": "Pokročilý", "progress": 0.55,
                          "best": "120 kg × 3", "next": "130 kg × 3"},
            "Kliky": {"level": 4, "title": "Středně pokročilý", "progress": 0.6,
                      "best": "28 opakování", "next": "35 opakování"},
            "Plank": {"level": 3, "title": "Začátečník", "progress": 0.3,
                      "best": "1:35 min", "next": "2:00 min"},
        },
    },
    "PS": {
        "name": "Petra Svobodová", "initials": "PS", "handle": "@petra.s",
        "bio": "Cvičím pro radost, dobrou náladu a energii.",
        "joined": "ve cvičení od listopadu 2026", "friends": 6,
        "streak": 6, "workouts": 21, "points": 1210, "avatar": None,
        "activity": [("Po", 0), ("Út", 30), ("St", 0), ("Čt", 35), ("Pá", 25), ("So", 20), ("Ne", 0)],
        "achievements": [
            {"title": "Série 7 dní", "desc": "7 dní cvičení v řadě", "kind": "streak", "unlocked": False},
            {"title": "První 5 km", "desc": "Uběhni 5 km v jednom tréninku", "kind": "run", "unlocked": False},
            {"title": "Tým", "desc": "Přidej 5 kamarádů", "kind": "social", "unlocked": True},
            {"title": "Vítěz týdne", "desc": "Skonči první v žebříčku", "kind": "trophy", "unlocked": False},
            {"title": "Ranní ptáče", "desc": "10 tréninků před 8:00", "kind": "early", "unlocked": False},
            {"title": "Železo", "desc": "50 silových tréninků", "kind": "weights", "unlocked": False},
        ],
        "exercise_levels": {
            "Bench press": {"level": 2, "title": "Začátečník", "progress": 0.5,
                            "best": "35 kg × 5", "next": "40 kg × 5"},
            "Dřep": {"level": 3, "title": "Začátečník", "progress": 0.65,
                     "best": "55 kg × 5", "next": "60 kg × 5"},
            "Mrtvý tah": {"level": 3, "title": "Začátečník", "progress": 0.4,
                          "best": "65 kg × 3", "next": "75 kg × 3"},
            "Kliky": {"level": 3, "title": "Začátečník", "progress": 0.7,
                      "best": "20 opakování", "next": "25 opakování"},
            "Plank": {"level": 2, "title": "Začátečník", "progress": 0.6,
                      "best": "1:15 min", "next": "1:45 min"},
        },
    },
}

WEEKDAYS = ["Po", "Út", "St", "Čt", "Pá", "So", "Ne"]

WORKOUT_TYPES = [
    ("Horní tělo", "upper"),
    ("Nohy", "legs"),
    ("Síla", "push"),
    ("Běh", "run"),
    ("Kardio", "cardio"),
    ("Core / čas", "time"),
]

DIFFICULTIES = ["Lehká", "Střední", "Těžká"]

EXERCISE_PRESETS = ["Bench press", "Dřep", "Mrtvý tah", "Přítahy", "Kliky", "Plank"]