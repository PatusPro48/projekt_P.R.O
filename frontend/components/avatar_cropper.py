"""Dialog pro ořez a posunutí profilové fotky do kruhového náhledu."""
import io
import flet as ft
from PIL import Image, ImageOps
import config as C

VIEW_SIZE = 240
OUTPUT_SIZE = 512
MIN_ZOOM = 1.0
MAX_ZOOM = 4.0


def _encode_png(img: Image.Image) -> bytes:
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    return buf.getvalue()


def open_avatar_cropper(page: ft.Page, raw_bytes: bytes, on_confirm):
    """Otevře modální dialog pro přiblížení a posunutí fotky před uložením."""
    orig = ImageOps.exif_transpose(Image.open(io.BytesIO(raw_bytes))).convert("RGBA")
    orig_w, orig_h = orig.size

    # Pro plynulý náhled použijeme zmenšenou kopii; finální ořez se bere z originálu
    preview_copy = orig.copy()
    preview_copy.thumbnail((1024, 1024), Image.Resampling.LANCZOS)
    preview_bytes = _encode_png(preview_copy)

    base_scale = max(VIEW_SIZE / orig_w, VIEW_SIZE / orig_h)
    view = {"zoom": 1.0, "left": 0.0, "top": 0.0}

    def dims(zoom):
        s = base_scale * zoom
        return orig_w * s, orig_h * s

    def clamp():
        dw, dh = dims(view["zoom"])
        view["left"] = max(VIEW_SIZE - dw, min(0.0, view["left"]))
        view["top"] = max(VIEW_SIZE - dh, min(0.0, view["top"]))

    # Výchozí vycentrování
    dw0, dh0 = dims(1.0)
    view["left"] = (VIEW_SIZE - dw0) / 2
    view["top"] = (VIEW_SIZE - dh0) / 2
    clamp()

    img_control = ft.Image(
        src=preview_bytes,
        width=dw0,
        height=dh0,
        left=view["left"],
        top=view["top"],
        fit=ft.BoxFit.FILL,
        gapless_playback=True,
    )
    zoom_label = ft.Text("100 %", size=12, color=C.MUTED, width=48, text_align=ft.TextAlign.RIGHT)

    def apply_view(update=True):
        clamp()
        dw, dh = dims(view["zoom"])
        img_control.width = dw
        img_control.height = dh
        img_control.left = view["left"]
        img_control.top = view["top"]
        zoom_label.value = f"{int(round(view['zoom'] * 100))} %"
        if update:
            img_control.update()
            zoom_label.update()

    def set_zoom(new_zoom, update_slider=False):
        old_zoom = view["zoom"]
        new_zoom = max(MIN_ZOOM, min(MAX_ZOOM, new_zoom))
        if new_zoom == old_zoom:
            return
        ratio = new_zoom / old_zoom
        center = VIEW_SIZE / 2
        view["left"] = center - (center - view["left"]) * ratio
        view["top"] = center - (center - view["top"]) * ratio
        view["zoom"] = new_zoom
        if update_slider:
            slider.value = new_zoom
            slider.update()
        apply_view()

    def on_pan(e: ft.DragUpdateEvent):
        if e.local_delta is None:
            return
        view["left"] += e.local_delta.x
        view["top"] += e.local_delta.y
        apply_view()

    def on_scroll(e: ft.ScrollEvent):
        step = -0.15 if e.scroll_delta.y > 0 else 0.15
        set_zoom(view["zoom"] + step, update_slider=True)

    def reset(e):
        view["zoom"] = 1.0
        dw, dh = dims(1.0)
        view["left"] = (VIEW_SIZE - dw) / 2
        view["top"] = (VIEW_SIZE - dh) / 2
        slider.value = 1.0
        slider.update()
        apply_view()

    def confirm(e):
        s = base_scale * view["zoom"]
        x0 = max(0, min(int(round(-view["left"] / s)), orig_w - 1))
        y0 = max(0, min(int(round(-view["top"] / s)), orig_h - 1))
        x1 = max(x0 + 1, min(int(round((VIEW_SIZE - view["left"]) / s)), orig_w))
        y1 = max(y0 + 1, min(int(round((VIEW_SIZE - view["top"]) / s)), orig_h))
        cropped = orig.crop((x0, y0, x1, y1)).resize((OUTPUT_SIZE, OUTPUT_SIZE), Image.Resampling.LANCZOS)
        page.pop_dialog()
        on_confirm(_encode_png(cropped))

    def cancel(e):
        page.pop_dialog()

    slider = ft.Slider(
        min=MIN_ZOOM,
        max=MAX_ZOOM,
        value=1.0,
        active_color=C.PRIMARY,
        expand=True,
        on_change=lambda e: set_zoom(e.control.value),
    )

    circle_preview = ft.GestureDetector(
        on_pan_update=on_pan,
        on_scroll=on_scroll,
        mouse_cursor=ft.MouseCursor.MOVE,
        content=ft.Container(
            width=VIEW_SIZE,
            height=VIEW_SIZE,
            border_radius=VIEW_SIZE / 2,
            clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
            border=ft.Border.all(3, C.PRIMARY),
            bgcolor=C.BG,
            content=ft.Stack([img_control], width=VIEW_SIZE, height=VIEW_SIZE),
        ),
    )

    dlg = ft.AlertDialog(
        modal=True,
        bgcolor=C.SURFACE,
        title=ft.Text("Upravit profilovou fotku", size=18, weight=ft.FontWeight.W_800, color=C.INK),
        content=ft.Column(
            [
                ft.Container(content=circle_preview, alignment=ft.Alignment.CENTER),
                ft.Text(
                    "Táhni fotku myší a přibliž posuvníkem",
                    size=12,
                    color=C.MUTED,
                    text_align=ft.TextAlign.CENTER,
                ),
                ft.Row(
                    [
                        ft.Icon(ft.Icons.ZOOM_IN_ROUNDED, size=20, color=C.PRIMARY),
                        slider,
                        zoom_label,
                    ],
                    spacing=6,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                ),
                ft.Container(
                    content=ft.TextButton(
                        "Resetovat výřez",
                        icon=ft.Icons.REFRESH_ROUNDED,
                        on_click=reset,
                        style=ft.ButtonStyle(color=C.MUTED),
                    ),
                    alignment=ft.Alignment.CENTER,
                ),
            ],
            tight=True,
            spacing=10,
            width=280,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        ),
        actions=[
            ft.TextButton("Zrušit", on_click=cancel),
            ft.Button(
                "Použít",
                on_click=confirm,
                style=ft.ButtonStyle(
                    bgcolor=C.PRIMARY,
                    color="#FFFFFF",
                    shape=ft.RoundedRectangleBorder(radius=12),
                ),
            ),
        ],
        actions_alignment=ft.MainAxisAlignment.END,
    )
    page.show_dialog(dlg)
