import flet as ft

def main(page: ft.Page):
    print("Icons module attributes starting with DASH:", [i for i in dir(ft.icons) if i.startswith("DASH")])
    page.window_close()

ft.app(target=main)
