import flet as ft
print("ft.Dropdown attributes:", [i for i in dir(ft.Dropdown) if "Option" in i])
try:
    print("ft.dropdown attributes:", [i for i in dir(ft.dropdown) if "Option" in i])
except:
    print("ft.dropdown (lowercase) not available")
