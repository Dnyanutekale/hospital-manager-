import flet as ft
print("Flet attributes with 'Fit':", [i for i in dir(ft) if "Fit" in i])
print("ft.Image attributes:", [i for i in dir(ft.Image) if "fit" in i.lower()])
