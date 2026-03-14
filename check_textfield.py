import flet as ft
print("ft.TextField attributes:", [i for i in dir(ft.TextField) if "prefix" in i or "text" in i.lower()])
