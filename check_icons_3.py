import flet as ft
try:
    print("ft.Icons.DASHBOARD:", ft.Icons.DASHBOARD)
except AttributeError:
    print("ft.Icons.DASHBOARD not found")

try:
    print("ft.icons.DASHBOARD:", ft.icons.DASHBOARD)
except AttributeError:
    print("ft.icons.DASHBOARD not found")

try:
    # Testing string based
    print("String 'dashboard' works in Icon control?")
    i = ft.Icon(name="dashboard")
    print("Created Icon object successfully")
except Exception as e:
    print("Icon creation failed:", e)
