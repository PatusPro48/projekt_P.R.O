"""Vytvoření nového tréninku."""
from datetime import date
import flet as ft
import api
import config as C
from components.ui import ICONS, card, page_title

WEEKDAYS = ["Po", "Út", "St", "Čt", "Pá", "So", "Ne"]
DIFFICULTIES = ["Lehká", "Střední", "Těžká"]


def _field(**kw):
    return ft.TextField(border_radius=14, bgcolor=C.SURFACE, border_color="transparent", **kw)


def _dropdown(**kw):
    return ft.Dropdown(border_radius=14, filled=True, fill_color=C.SURFACE, border_color="transparent", **kw)


def _format_exercise_detail(sets_raw: str, reps_raw: str) -> str:
    sets = (sets_raw or "").strip()
    reps = (reps_raw or "").strip()
    if sets and reps:
        return f"{sets} × {reps}"
    return reps or (f"{sets} ×" if sets else "1 série")


def build(state, go):
    types = api.get_workout_types()                   # [(popisek, druh)]
    presets = api.get_exercise_presets()              # [název cviku]
    exercises: list[tuple[str, str]] = []             # [(název, "4 × 8")]

    title = _field(label="Název", hint_text="např. Horní tělo", max_length=40)
    day = _dropdown(
        label="Den",
        value=WEEKDAYS[date.today().weekday()],
        expand=True,
        options=[ft.DropdownOption(key=d, text=d) for d in WEEKDAYS],
    )
    workout_type = _dropdown(
        label="Typ tréninku",
        value=types[0][0],
        expand=True,
        options=[ft.DropdownOption(key=lbl, text=lbl) for lbl, _ in types],
    )
    duration = _field(
        label="Délka",
        value="45",
        keyboard_type=ft.KeyboardType.NUMBER,
        suffix="min",
        expand=True,
    )
    difficulty = _dropdown(
        label="Obtížnost",
        value="Střední",
        expand=True,
        options=[ft.DropdownOption(key=d, text=d) for d in DIFFICULTIES],
    )
    note = _field(label="Poznámka (nepovinné)", multiline=True, min_lines=2, max_lines=3)

    ex_name = _field(label="Název cviku", hint_text="např. Bench press")
    ex_sets = _field(label="Série", value="3", keyboard_type=ft.KeyboardType.NUMBER, expand=True)
    ex_reps = _field(label="Opakování / čas", value="10", hint_text="10 nebo 45 s", expand=True)

    exercises_col = ft.Column(spacing=6)
    ex_counter = ft.Text("0 cviků", size=13, color=C.MUTED)

    def _plural_exercises(n: int) -> str:
        if n == 1:
            return "1 cvik"
        if 2 <= n <= 4:
            return f"{n} cviky"
        return f"{n} cviků"

    def refresh_exercises(update=True):
        ex_counter.value = _plural_exercises(len(exercises))
        if not exercises:
            exercises_col.controls = [
                ft.Text("Zatím žádný cvik. Můžeš přidat cviky níže nebo uložit volný trénink.",
                        size=13, color=C.MUTED)
            ]
        else:
            kind = next(k for lbl, k in types if lbl == workout_type.value)
            rows = []
            for idx, (name, detail) in enumerate(exercises):
                rows.append(
                    ft.Row([
                        ft.Container(
                            ft.Icon(ICONS[kind], color=C.PRIMARY, size=18),
                            width=34, height=34, border_radius=10,
                            bgcolor=C.PRIMARY_SOFT, alignment=ft.Alignment.CENTER,
                        ),
                        ft.Column([
                            ft.Text(name, size=14, weight=ft.FontWeight.W_700, color=C.INK),
                            ft.Text(detail, size=12, color=C.MUTED),
                        ], spacing=0, expand=True),
                        ft.IconButton(
                            icon=ft.Icons.DELETE_OUTLINE,
                            icon_color=C.MUTED,
                            icon_size=20,
                            tooltip="Odebrat cvik",
                            on_click=lambda e, i=idx: remove_exercise(i),
                        ),
                    ], spacing=10, vertical_alignment=ft.CrossAxisAlignment.CENTER)
                )
            exercises_col.controls = rows
        if update:
            exercises_col.update()
            ex_counter.update()

    def remove_exercise(index: int):
        if 0 <= index < len(exercises):
            exercises.pop(index)
            refresh_exercises()

    def add_exercise(e=None):
        name = (ex_name.value or "").strip()
        if not name:
            ex_name.error = "Zadej název cviku"
            ex_name.update()
            return
        ex_name.error = None
        detail = _format_exercise_detail(ex_sets.value, ex_reps.value)
        exercises.append((name, detail))
        ex_name.value = ""
        ex_name.update()
        refresh_exercises()

    def pick_preset(preset_name: str):
        ex_name.value = preset_name
        ex_name.error = None
        ex_name.update()

    def on_type_change(e):
        if exercises:
            refresh_exercises()

    workout_type.on_select = on_type_change
    refresh_exercises(update=False)

    preset_chips = ft.Row(
        [
            ft.Container(
                ft.Text(p, size=12, weight=ft.FontWeight.W_600, color=C.PRIMARY),
                padding=ft.Padding.symmetric(horizontal=10, vertical=6),
                border_radius=16,
                bgcolor=C.PRIMARY_SOFT,
                on_click=lambda e, name=p: pick_preset(name),
            )
            for p in presets
        ],
        wrap=True, spacing=6, run_spacing=6,
    )

    def create(e):
        ok = True
        if not (title.value or "").strip():
            title.error, ok = "Zadej název tréninku", False
        else:
            title.error = None
        try:
            mins = int((duration.value or "").strip())
            if mins <= 0:
                raise ValueError
            duration.error = None
        except ValueError:
            duration.error, ok = "Zadej kladné číslo", False
        title.update()
        duration.update()
        if not ok:
            return

        pending_name = (ex_name.value or "").strip()
        if pending_name:
            exercises.append((pending_name, _format_exercise_detail(ex_sets.value, ex_reps.value)))

        kind = next(k for lbl, k in types if lbl == workout_type.value)
        new = api.create_session({
            "title": title.value.strip(),
            "day": day.value,
            "kind": kind,
            "duration": mins,
            "difficulty": difficulty.value,
            "exercises": list(exercises),
            "note": (note.value or "").strip(),
        })
        go("workout", session_id=new["id"])

    return ft.Column([
        ft.Row([
            ft.IconButton(icon=ft.Icons.ARROW_BACK, icon_color=C.INK, on_click=lambda e: go(1)),
            ft.Text("Zpět do plánu", size=14, color=C.MUTED),
        ], spacing=0),
        page_title("Nový trénink", "Naplánuj si trénink a cviky"),
        title,
        ft.Row([day, workout_type], spacing=10),
        ft.Row([duration, difficulty], spacing=10),
        ft.Row([
            ft.Text("Cviky", size=18, weight=ft.FontWeight.W_700, color=C.INK),
            ex_counter,
        ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
        card(exercises_col, padding=14),
        card(ft.Column([
            ft.Text("Přidat cvik", size=14, weight=ft.FontWeight.W_700, color=C.INK),
            preset_chips,
            ex_name,
            ft.Row([ex_sets, ex_reps], spacing=10),
            ft.OutlinedButton(
                "Přidat cvik",
                icon=ft.Icons.ADD,
                height=44,
                on_click=add_exercise,
                style=ft.ButtonStyle(color=C.PRIMARY, shape=ft.RoundedRectangleBorder(radius=14)),
            ),
        ], spacing=10), padding=14),
        note,
        ft.Button(
            "Vytvořit trénink",
            icon=ft.Icons.CHECK,
            height=50,
            on_click=create,
            style=ft.ButtonStyle(bgcolor=C.PRIMARY, color="#FFFFFF",
                                 shape=ft.RoundedRectangleBorder(radius=14)),
        ),
        ft.TextButton("Zrušit", on_click=lambda e: go(1), style=ft.ButtonStyle(color=C.MUTED)),
        ft.Container(height=16),
    ], spacing=14, scroll=ft.ScrollMode.AUTO, expand=True)
