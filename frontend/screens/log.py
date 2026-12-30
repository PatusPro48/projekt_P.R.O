"""Záznam tréninku včetně váhy v kg pro jednotlivé série a detekce nových PR."""
import re
import flet as ft
import api
import config as C
from components.ui import page_title, card


def _parse_sets_target(spec: str):
    """'4 × 8' -> (4, 8, False), '3 × 45 s' -> (3, 45, True)."""
    m = re.match(r"(\d+)\s*[×x]\s*(\d+)\s*(s|min)?", (spec or "").strip(), re.IGNORECASE)
    if not m:
        return (1, 0, False)
    num_sets = max(1, int(m.group(1)))
    value = int(m.group(2))
    unit = (m.group(3) or "").lower()
    if unit == "min":
        return (num_sets, value * 60, True)
    return (num_sets, value, unit == "s")


def _parse_float(text: str):
    raw = (text or "").strip().replace(",", ".")
    if not raw:
        return None
    try:
        v = float(raw)
        return v if v > 0 else None
    except ValueError:
        return None


def _parse_int(text: str):
    raw = (text or "").strip()
    if not raw:
        return None
    try:
        v = int(float(raw.replace(",", ".")))
        return v if v > 0 else None
    except ValueError:
        return None


def _num_field(value="", hint="", suffix="", width=92, on_change=None):
    return ft.TextField(
        value=value,
        hint_text=hint,
        suffix=ft.Text(suffix, size=11, color=C.MUTED) if suffix else None,
        width=width,
        height=40,
        text_size=14,
        content_padding=ft.Padding.symmetric(horizontal=10, vertical=8),
        keyboard_type=ft.KeyboardType.NUMBER,
        bgcolor=C.BG,
        border=ft.OutlineInputBorder(
            border_radius=10,
            side=ft.BorderSide(color="transparent"),
        ),
        on_change=on_change,
    )


def build(state, go, session_id=None):
    session = api.get_session(session_id) if session_id else None
    workout_title = session["title"] if session else api.get_today()["title"]
    exercises = session["exercises"] if session else api.get_exercises()

    bar = ft.ProgressBar(value=0, color=C.PRIMARY, bgcolor=C.PRIMARY_SOFT, height=8, border_radius=4)
    counter = ft.Text(f"0 / {len(exercises)} cviků", size=13, color=C.MUTED)
    boxes = []
    exercise_records = []

    def update_progress(e=None):
        total = max(len(boxes), 1)
        n = sum(1 for b in boxes if b.value)
        bar.value = n / total
        counter.value = f"{n} / {len(boxes)} cviků"
        bar.update()
        counter.update()

    exercise_cards = []
    for name, spec in exercises:
        num_sets, target_val, is_time = _parse_sets_target(spec)
        pr_info = api.get_exercise_pr(name)
        unit = pr_info["unit"] if pr_info else "kg"
        is_reps_only = unit == "opak."
        is_timed = is_time or unit == "s"

        cb = ft.Checkbox(value=False, on_change=update_progress, active_color=C.PRIMARY)
        boxes.append(cb)

        pr_badge = ft.Container(
            visible=False,
            padding=ft.Padding.symmetric(horizontal=8, vertical=3),
            border_radius=12,
            bgcolor="#FFF4CC",
            content=ft.Row(
                [
                    ft.Icon(ft.Icons.EMOJI_EVENTS, size=13, color=C.GOLD),
                    ft.Text("Nové PR!", size=11, weight=ft.FontWeight.W_700, color="#9C6B00"),
                ],
                spacing=3,
                tight=True,
            ),
        )

        sets_col = ft.Column(spacing=6)
        set_inputs = []

        def check_live_pr(e=None, badge=pr_badge, inputs=set_inputs, info=pr_info,
                          timed=is_timed, reps_only=is_reps_only):
            if not info:
                return
            beat = False
            for w_tf, r_tf in inputs:
                w = _parse_float(w_tf.value)
                r = _parse_int(r_tf.value)
                if timed:
                    if r and info["seconds"] is not None and r > info["seconds"]:
                        beat = True
                        break
                elif reps_only:
                    if r and info["reps"] is not None and r > info["reps"]:
                        beat = True
                        break
                else:
                    if w is not None:
                        if info["weight"] is None:
                            beat = True
                            break
                        if w > info["weight"] or (w == info["weight"] and (r or 0) > (info["reps"] or 0)):
                            beat = True
                            break
            if badge.visible != beat:
                badge.visible = beat
                badge.update()

        def add_set_row(idx=None, weight_default="", reps_default=None, update=False,
                        scol=sets_col, inputs=set_inputs, timed=is_timed,
                        reps_only=is_reps_only, on_pr=check_live_pr, tv=target_val, info=pr_info):
            row_idx = idx if idx is not None else len(inputs) + 1
            if reps_default is None:
                reps_default = str(tv) if tv else ""
            if timed:
                w_hint = "0"
                r_hint = "s"
                w_suffix = "kg"
                r_suffix = "s"
            else:
                w_hint = (str(int(info["weight"])) if info and info["weight"] and float(info["weight"]).is_integer()
                          else (str(info["weight"]).replace(".", ",") if info and info["weight"] else "0"))
                r_hint = "opak."
                w_suffix = "kg"
                r_suffix = "×"

            w_tf = _num_field(value=weight_default, hint=w_hint if not reps_only else "0",
                              suffix=w_suffix, width=96, on_change=on_pr)
            r_tf = _num_field(value=reps_default, hint=r_hint,
                              suffix=r_suffix, width=78, on_change=on_pr)
            inputs.append((w_tf, r_tf))
            scol.controls.append(
                ft.Row(
                    [
                        ft.Text(f"{row_idx}.", width=22, size=13,
                                weight=ft.FontWeight.W_600, color=C.MUTED),
                        w_tf,
                        ft.Text("•" if timed else "×", size=13, color=C.MUTED),
                        r_tf,
                    ],
                    spacing=8,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                )
            )
            if update:
                scol.update()

        for i in range(1, num_sets + 1):
            add_set_row(idx=i, update=False)

        exercise_records.append({
            "name": name,
            "is_time": is_timed,
            "inputs": set_inputs,
        })

        pr_text = (
            ft.Text(f"PR: {pr_info['best']}", size=11, color=C.MUTED)
            if pr_info and pr_info["best"] else ft.Text("Bez PR", size=11, color=C.MUTED)
        )

        w_hdr = "Zátěž (kg)" if (is_timed or is_reps_only) else "Váha (kg)"
        r_hdr = "Čas (s)" if is_timed else "Opak."

        header = ft.Row(
            [
                cb,
                ft.Column(
                    [
                        ft.Row([
                            ft.Text(name, size=15, weight=ft.FontWeight.W_700, color=C.INK),
                            pr_badge,
                        ], spacing=8, wrap=True),
                        ft.Row([
                            ft.Text(spec, size=12, color=C.MUTED),
                            ft.Text("•", size=12, color=C.MUTED),
                            pr_text,
                        ], spacing=6),
                    ],
                    spacing=1,
                    expand=True,
                ),
            ],
            spacing=4,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        )

        col_labels = ft.Row(
            [
                ft.Container(width=22),
                ft.Text(w_hdr, size=11, color=C.MUTED, width=96),
                ft.Container(width=8),
                ft.Text(r_hdr, size=11, color=C.MUTED, width=78),
            ],
            spacing=8,
        )

        add_btn = ft.TextButton(
            "Přidat sérii",
            icon=ft.Icons.ADD,
            style=ft.ButtonStyle(color=C.PRIMARY),
            on_click=lambda e, fn=add_set_row: fn(update=True),
        )

        exercise_cards.append(
            card(
                ft.Column([header, col_labels, sets_col, add_btn], spacing=6),
                padding=14,
            )
        )

    def finish(e):
        entries = []
        for rec in exercise_records:
            logged_sets = []
            for w_tf, r_tf in rec["inputs"]:
                w = _parse_float(w_tf.value)
                r = _parse_int(r_tf.value)
                if w is not None or (rec["is_time"] and r is not None) or (r is not None and api.get_exercise_pr(rec["name"])["unit"] == "opak."):
                    logged_sets.append({"weight": w, "reps": r})
            if logged_sets:
                entries.append({
                    "exercise": rec["name"],
                    "is_time": rec["is_time"],
                    "sets": logged_sets,
                })

        result = api.record_workout(entries, session_id=session_id)
        new_prs = result["new_prs"]
        dest = 1 if session_id else 0

        if new_prs:
            pr_rows = [
                ft.Row(
                    [
                        ft.Icon(ft.Icons.EMOJI_EVENTS, size=18, color=C.GOLD),
                        ft.Column(
                            [
                                ft.Text(ex, size=14, weight=ft.FontWeight.W_700, color=C.INK),
                                ft.Text(
                                    f"{old} → {new}" if old else f"První záznam: {new}",
                                    size=12, color=C.MUTED,
                                ),
                            ],
                            spacing=0,
                            expand=True,
                        ),
                    ],
                    spacing=10,
                )
                for ex, old, new in new_prs
            ]

            def close_to(target):
                e.page.pop_dialog()
                go(target)

            dlg = ft.AlertDialog(
                modal=True,
                bgcolor=C.SURFACE,
                title=ft.Text(
                    "Nové PR!" if len(new_prs) == 1 else f"{len(new_prs)} nová PR!",
                    size=20, weight=ft.FontWeight.W_800, color=C.INK,
                ),
                content=ft.Column(
                    [
                        ft.Text(
                            f"Trénink uložen (+{result['points_added']} b.). Přepsali jsme ti rekordy na profilu:",
                            size=13, color=C.MUTED,
                        ),
                        *pr_rows,
                    ],
                    tight=True,
                    spacing=10,
                    width=280,
                ),
                actions=[
                    ft.TextButton("Hotovo", on_click=lambda ev: close_to(dest)),
                    ft.Button(
                        "Zobrazit profil",
                        on_click=lambda ev: close_to(4),
                        style=ft.ButtonStyle(
                            bgcolor=C.PRIMARY, color="#FFFFFF",
                            shape=ft.RoundedRectangleBorder(radius=12),
                        ),
                    ),
                ],
                actions_alignment=ft.MainAxisAlignment.END,
            )
            e.page.show_dialog(dlg)
        else:
            e.page.show_dialog(
                ft.SnackBar(
                    ft.Text(f"Trénink uložen (+{result['points_added']} b.)"),
                    bgcolor=C.PRIMARY,
                )
            )
            go(dest)

    return ft.Column([
        page_title("Záznam", workout_title),
        card(ft.Column([
            ft.Row([ft.Text("Postup", weight=ft.FontWeight.W_700, color=C.INK), counter],
                   alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
            bar,
        ], spacing=10)),
        *exercise_cards,
        ft.Button("Dokončit trénink", height=50, on_click=finish,
                  style=ft.ButtonStyle(bgcolor=C.PRIMARY, color="#FFFFFF",
                                       shape=ft.RoundedRectangleBorder(radius=14))),
        ft.Container(height=16),
    ], spacing=14, scroll=ft.ScrollMode.AUTO, expand=True)
