import httpx
import mocks
import config as C


def _real(name):
    raise NotImplementedError(f"API '{name}' zatím není napojeno na backend ({C.API_URL})")


def login(email: str, password: str) -> dict:
    if C.USE_MOCKS:
        return mocks.USER
    r = httpx.post(f"{C.API_URL.rstrip('/')}/auth/login",
                   json={"email": email, "password": password}, timeout=60)
    r.raise_for_status()
    return r.json()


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


def get_exercise_leaderboards() -> dict:
    return mocks.EXERCISE_LEADERBOARDS if C.USE_MOCKS else _real("exercise_leaderboards")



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



def get_challenge(cid: str) -> dict:
    if not C.USE_MOCKS:
        return _real("challenge")
    return next(c for c in mocks.CHALLENGES if c["id"] == cid)


def get_challenge_board(cid: str) -> list:
    return mocks.CHALLENGE_BOARDS.get(cid, []) if C.USE_MOCKS else _real("challenge_board")


def join_challenge(cid: str) -> dict:
    if not C.USE_MOCKS:
        return _real("join_challenge")
    c = get_challenge(cid)
    if not c["joined"]:
        c["joined"] = True
        c["participants"] += 1
        board = mocks.CHALLENGE_BOARDS.setdefault(cid, [])
        board.append((str(len(board) + 1), "Tomáš (ty)", "TK", 0, True))
    return c



def get_challenge_types() -> list:
    return mocks.CHALLENGE_TYPES if C.USE_MOCKS else _real("challenge_types")

def get_friends() -> list:
    return mocks.FRIENDS if C.USE_MOCKS else _real("friends")

def create_challenge(data: dict) -> dict:
    """data: title, description, kind, unit, goal_value, start (date), days, invited (jména), public."""
    if not C.USE_MOCKS:
        return _real("create_challenge")
    from datetime import date, timedelta
    start, days = data["start"], data["days"]
    end = start + timedelta(days=days - 1)
    today = date.today()
    if start > today:
        time_label = f"začíná {start.day}. {start.month}."
    else:
        left = max((end - today).days + 1, 0)
        time_label = (f"zbývá {left} den" if left == 1 else
                      f"zbývají {left} dny" if 2 <= left <= 4 else f"zbývá {left} dní")
    if start.month == end.month:
        period = f"{start.day}.–{end.day}. {end.month}."
    else:
        period = f"{start.day}. {start.month}.–{end.day}. {end.month}."
    invited = data["invited"]
    next_num = max(
        (int(item["id"][1:]) for item in mocks.CHALLENGES
         if item.get("id", "").startswith("c") and item["id"][1:].isdigit()),
        default=0,
    ) + 1
    cid = f"c{next_num}"
    c = {
        "id": cid, "title": data["title"],
        "subtitle": f"S kamarády: {len(invited)}" if invited else "Jen ty",
        "kind": data["kind"], "color": mocks.KIND_COLORS.get(data["kind"], C.PRIMARY),
        "joined": True, "goal_value": data["goal_value"], "my_value": 0, "unit": data["unit"],
        "progress": 0.0, "time_label": time_label, "period": period,
        "participants": 1 + len(invited),
        "description": data["description"] or "Bez popisu.",
        "rules": ["Počítá se vše, co zapíšeš v záložce Záznam."]
                 + ([] if data["public"] else ["Challenge je jen pro pozvané."]),
    }
    mocks.CHALLENGES.insert(0, c)
    mocks.CHALLENGE_BOARDS[cid] = [("1", "Tomáš (ty)", "TK", 0, True)]
    return c


def delete_challenge(cid: str) -> None:
    if not C.USE_MOCKS:
        return _real("delete_challenge")
    mocks.CHALLENGES[:] = [c for c in mocks.CHALLENGES if c["id"] != cid]
    mocks.CHALLENGE_BOARDS.pop(cid, None)


def get_workout_types() -> list:
    return mocks.WORKOUT_TYPES if C.USE_MOCKS else _real("workout_types")


def get_exercise_presets() -> list:
    return mocks.EXERCISE_PRESETS if C.USE_MOCKS else _real("exercise_presets")


def get_session(sid: str) -> dict:
    if not C.USE_MOCKS:
        return _real("session")
    return next(s for s in mocks.SESSIONS if s["id"] == sid)


def set_session_status(sid: str, status: str) -> dict:
    if not C.USE_MOCKS:
        return _real("set_session_status")
    s = get_session(sid)
    s["status"] = status
    return s


def create_session(data: dict) -> dict:
    """data: title, day, kind, duration (int), difficulty, exercises (list[(name, detail)]), note."""
    if not C.USE_MOCKS:
        return _real("create_session")
    exercises = data["exercises"]
    duration = data["duration"]
    if exercises:
        n = len(exercises)
        word = "cvik" if n == 1 else "cviky" if 2 <= n <= 4 else "cviků"
        meta = f"{duration} min • {n} {word}"
    else:
        kind_label = next((lbl for lbl, k in mocks.WORKOUT_TYPES if k == data["kind"]), data["difficulty"])
        meta = f"{duration} min • {kind_label.lower()}"
    next_num = max(
        (int(s["id"][1:]) for s in mocks.SESSIONS if s.get("id", "").startswith("s") and s["id"][1:].isdigit()),
        default=0,
    ) + 1
    session = {
        "id": f"s{next_num}",
        "day": data["day"],
        "title": data["title"],
        "meta": meta,
        "kind": data["kind"],
        "status": "planned",
        "duration": duration,
        "difficulty": data["difficulty"],
        "exercises": exercises,
        "note": data.get("note", ""),
    }
    day_order = {d: i for i, d in enumerate(mocks.WEEKDAYS)}
    mocks.SESSIONS.append(session)
    mocks.SESSIONS.sort(key=lambda s: day_order.get(s["day"], 99))
    return session