import flet as ft
import api, state
import config as C

def build(page, on_success):
    email = ft.TextField(label="E-mail")
    password = ft.TextField(label="Heslo", password=True, can_reveal_password=True)
    error = ft.Text(color=ft.Colors.RED)

    def do_login(e):
        try:
            state.token = api.login(email.value, password.value)["access_token"]
            on_success()
        except Exception:
            error.value = "Přihlášení se nezdařilo"
            page.update()

    return ft.Column([email, password, ft.Button("Přihlásit", on_click=do_login), error])

def build(on_login):
    email = ft.TextField(label="E-mail", value="tomas@example.com", border_radius=14,
                         bgcolor=C.SURFACE, border_color="transparent")
    password = ft.TextField(label="Heslo", password=True, can_reveal_password=True,
                            border_radius=14, bgcolor=C.SURFACE, border_color="transparent")
    error = ft.Text("", color=C.STREAK, size=13)

    def submit(e):
        try:
            user = api.login(email.value, password.value)
        except Exception as ex:           # např. backend neodpovídá
            error.value = f"Přihlášení se nezdařilo: {ex}"
            error.update()
            return
        on_login(user)

    return ft.Container(
        padding=24, expand=True, bgcolor=C.BG,
        content=ft.Column([
            ft.Container(height=60),
            ft.Container(ft.Icon(ft.Icons.BOLT, color="#FFFFFF", size=34), width=64, height=64,
                         border_radius=20, bgcolor=C.PRIMARY, alignment=ft.Alignment.CENTER),
            ft.Text("FIT", size=36, weight=ft.FontWeight.W_800, color=C.INK),
            ft.Text("Trénuj chytře. Porážej kamarády.", size=14, color=C.MUTED),
            ft.Container(height=24),
            email, password, error,
            ft.Button("Přihlásit se", on_click=submit, height=50,
                      style=ft.ButtonStyle(bgcolor=C.PRIMARY, color="#FFFFFF",
                                           shape=ft.RoundedRectangleBorder(radius=14))),
        ], spacing=12, scroll=ft.ScrollMode.AUTO),
    )
