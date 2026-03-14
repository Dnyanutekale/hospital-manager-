import flet as ft
print("ft.Dropdown attributes:", [i for i in dir(ft.Dropdown) if "Option" in i])
try:
    print("ft.dropdown attributes:", [i for i in dir(ft.dropdown) if "Option" in i])
except:
    print("ft.dropdown not available")

try:
    o = ft.dropdown.Option("test")
    print("ft.dropdown.Option works")
except Exception as e:
    print("ft.dropdown.Option failed:", e)

try:
    o = ft.DropdownOption("test")
    print("ft.DropdownOption works")
except Exception as e:
    print("ft.DropdownOption failed:", e)
