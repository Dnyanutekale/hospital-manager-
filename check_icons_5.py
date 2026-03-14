import flet as ft
print("Shuttle icons:", [i for i in dir(ft.Icons) if "SHUTTLE" in i])
print("Shipping icons:", [i for i in dir(ft.Icons) if "SHIPPING" in i])
print("Emergency icons:", [i for i in dir(ft.Icons) if "EMERGENCY" in i])
