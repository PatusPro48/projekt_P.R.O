import flet as ft
import api
from components.ui import page_title, section_title, card, challenge_card
from components.leaderboard_row import leaderboard_row

def build(page):
    return ft.Text("Přehled")

def build(state, go):
    return ft.Column([
        page_title("Sociální", "Porovnej se s kamarády"),
        section_title("Žebříček týdne"),
        card(ft.Column([leaderboard_row(*r) for r in api.get_leaderboard()], spacing=2), padding=8),
        section_title("Challenge"),
        *[challenge_card(c, width=None) for c in api.get_challenges()],
        ft.Container(height=16),
    ], spacing=14, scroll=ft.ScrollMode.AUTO, expand=True)
