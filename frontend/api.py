import re
import unicodedata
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


def get_user_profile(initials: str) -> dict:
    if not C.USE_MOCKS:
        return _real("user_profile")
    return mocks.USERS[initials]


def _norm(text: str) -> str:
    nfkd = unicodedata.normalize("NFKD", text or "")
    return "".join(ch for ch in nfkd if not unicodedata.combining(ch)).lower().strip()


def search_profiles(query: str = "") -> list:
    if not C.USE_MOCKS:
        return _real("search_profiles")
    friend_initials = {i for _, i in mocks.FRIENDS}
    all_users = [
        {**mocks.PROFILE, "is_me": True, "is_friend": False},
        *[{**u, "is_me": False, "is_friend": u["initials"] in friend_initials} for u in mocks.USERS.values()],
    ]
    all_users.sort(key=lambda u: u["points"], reverse=True)
    q = _norm(query)
    if not q:
        return all_users
    return [
        u for u in all_users
        if q in _norm(u["name"]) or q in _norm(u["handle"]) or q in _norm(u["initials"]) or q in _norm(u.get("bio", ""))
    ]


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


def _fmt_weight(w: float) -> str:
    if float(w).is_integer():
        return str(int(w))
    return f"{w:g}".replace(".", ",")


def _parse_best_kg(text: str):
    m = re.search(r"(\d+(?:[.,]\d+)?)\s*kg(?:\s*[×x]\s*(\d+))?", text or "")
    if not m:
        return None
    w = float(m.group(1).replace(",", "."))
    reps = int(m.group(2)) if m.group(2) else 0
    return (w, reps)


def _parse_best_reps(text: str):
    m = re.search(r"(\d+)\s*opak", text or "")
    return int(m.group(1)) if m else None


def _parse_best_time_s(text: str):
    if not text:
        return None
    m_min = re.search(r"(\d+):(\d+)\s*min", text)
    if m_min:
        return int(m_min.group(1)) * 60 + int(m_min.group(2))
    m_sec = re.search(r"(\d+)\s*s", text)
    return int(m_sec.group(1)) if m_sec else None


def _level_title(level: int) -> str:
    if level <= 3:
        return "Začátečník"
    if level == 4:
        return "Středně pokročilý"
    if level <= 6:
        return "Pokročilý"
    return "Expert"


def _fmt_time(seconds: int) -> str:
    if seconds >= 60:
        return f"{seconds // 60}:{seconds % 60:02d} min"
    return f"{seconds} s"


def _update_leaderboard_me(board_name: str, new_value):
    board = mocks.EXERCISE_LEADERBOARDS.get(board_name)
    if not board:
        return
    rows = board["rows"]
    updated = [
        (pos, name, initials, new_value if me else val, me)
        for pos, name, initials, val, me in rows
    ]
    updated.sort(key=lambda r: r[3], reverse=True)
    reindexed = [(str(i + 1), name, initials, val, me)
                 for i, (_, name, initials, val, me) in enumerate(updated)]
    board["rows"] = reindexed
    if board_name == "Celkem (týden)":
        mocks.LEADERBOARD[:] = reindexed


def get_exercise_pr(name: str):
    """Vrátí aktuální PR daného cviku (nebo None)."""
    if not C.USE_MOCKS:
        return None
    lv = mocks.EXERCISE_LEVELS.get(name)
    board = mocks.EXERCISE_LEADERBOARDS.get(name)
    unit = board["unit"] if board else "kg"
    if not lv:
        return {"unit": unit, "best": None, "weight": None, "reps": None, "seconds": None}
    best = lv["best"]
    w_info = _parse_best_kg(best)
    return {
        "unit": unit,
        "best": best,
        "weight": w_info[0] if w_info else None,
        "reps": w_info[1] if w_info else _parse_best_reps(best),
        "seconds": _parse_best_time_s(best),
    }


def record_workout(entries: list, session_id: str = None) -> dict:
    """Uloží zapsaný trénink (včetně vah v kg) a automaticky aktualizuje PR na profilu i v žebříčcích."""
    if not C.USE_MOCKS:
        return _real("record_workout")

    new_prs = []
    for entry in entries:
        name = entry["exercise"]
        sets = entry["sets"]
        if not sets:
            continue
        is_time = entry.get("is_time", False)
        board = mocks.EXERCISE_LEADERBOARDS.get(name)
        unit = board["unit"] if board else "kg"
        lv = mocks.EXERCISE_LEVELS.get(name)

        if is_time or unit == "s":
            best_s = max((s["reps"] for s in sets if s.get("reps")), default=0)
            if best_s <= 0:
                continue
            old_best = lv["best"] if lv else None
            old_s = _parse_best_time_s(old_best) or 0
            if best_s > old_s:
                new_best = _fmt_time(best_s)
                if lv:
                    lv["best"] = new_best
                    next_s = _parse_best_time_s(lv["next"]) or (best_s + 30)
                    if best_s >= next_s:
                        lv["level"] += 1
                        lv["title"] = _level_title(lv["level"])
                        lv["next"] = _fmt_time(best_s + 30)
                        lv["progress"] = 0.15
                    else:
                        span = max(next_s - old_s, 1)
                        lv["progress"] = min(0.95, max(0.05, lv["progress"] + (best_s - old_s) / span * (1 - lv["progress"])))
                else:
                    mocks.EXERCISE_LEVELS[name] = {
                        "level": 1, "title": "Začátečník", "progress": 0.2,
                        "best": new_best, "next": _fmt_time(best_s + 30),
                    }
                _update_leaderboard_me(name, best_s)
                new_prs.append((name, old_best, new_best))
            continue

        if unit == "opak.":
            best_r = max((s["reps"] for s in sets if s.get("reps")), default=0)
            if best_r <= 0:
                continue
            old_best = lv["best"] if lv else None
            old_r = _parse_best_reps(old_best) or 0
            if best_r > old_r:
                new_best = f"{best_r} opakování"
                if lv:
                    lv["best"] = new_best
                    next_r = _parse_best_reps(lv["next"]) or (best_r + 10)
                    if best_r >= next_r:
                        lv["level"] += 1
                        lv["title"] = _level_title(lv["level"])
                        lv["next"] = f"{best_r + 10} opakování"
                        lv["progress"] = 0.15
                    else:
                        lv["progress"] = min(0.95, max(0.05, best_r / next_r))
                else:
                    mocks.EXERCISE_LEVELS[name] = {
                        "level": 1, "title": "Začátečník", "progress": 0.2,
                        "best": new_best, "next": f"{best_r + 10} opakování",
                    }
                _update_leaderboard_me(name, best_r)
                new_prs.append((name, old_best, new_best))
            continue

        # Silový cvik měřený v kg
        weighted = [(s["weight"], s.get("reps") or 0) for s in sets if s.get("weight") and s["weight"] > 0]
        if not weighted:
            continue
        best_w, best_r = max(weighted, key=lambda pair: (pair[0], pair[1]))
        old_best = lv["best"] if lv else None
        old_info = _parse_best_kg(old_best) if old_best else None
        is_new_pr = (
            old_info is None
            or best_w > old_info[0]
            or (best_w == old_info[0] and best_r > old_info[1])
        )
        if is_new_pr:
            new_best = f"{_fmt_weight(best_w)} kg × {best_r}" if best_r > 0 else f"{_fmt_weight(best_w)} kg"
            if lv:
                lv["best"] = new_best
                next_info = _parse_best_kg(lv["next"])
                next_w = next_info[0] if next_info else best_w + 5
                next_r = next_info[1] if next_info else (best_r or 5)
                if best_w >= next_w:
                    lv["level"] += 1
                    lv["title"] = _level_title(lv["level"])
                    lv["next"] = f"{_fmt_weight(best_w + 5)} kg × {next_r}"
                    lv["progress"] = 0.15
                else:
                    old_w = old_info[0] if old_info else max(best_w - 5, 0)
                    gain = (best_w - old_w) / max(next_w - old_w, 1)
                    lv["progress"] = min(0.95, max(0.05, lv["progress"] + gain * (1 - lv["progress"])))
            else:
                mocks.EXERCISE_LEVELS[name] = {
                    "level": 1, "title": "Začátečník", "progress": 0.2,
                    "best": new_best,
                    "next": f"{_fmt_weight(best_w + 5)} kg × {best_r or 5}",
                }
            if board and unit == "kg":
                val = int(best_w) if float(best_w).is_integer() else best_w
                _update_leaderboard_me(name, val)
            new_prs.append((name, old_best, new_best))

    points_added = 50 + 100 * len(new_prs)
    mocks.PROFILE["workouts"] += 1
    mocks.USER["workouts"] += 1
    mocks.PROFILE["points"] += points_added
    mocks.USER["points"] = mocks.PROFILE["points"]
    _update_leaderboard_me("Celkem (týden)", mocks.PROFILE["points"])

    if session_id:
        s = get_session(session_id)
        s["status"] = "done"
        s["logged_sets"] = entries

    return {"new_prs": new_prs, "points_added": points_added}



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