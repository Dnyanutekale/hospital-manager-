import flet as ft
print("Ambulance icons:", [i for i in dir(ft.Icons) if "AMBULANCE" in i])
print("Blood icons:", [i for i in dir(ft.Icons) if "BLOOD" in i])
print("Staff/People icons:", [i for i in dir(ft.Icons) if "PEOPLE" in i])
print("Face icons:", [i for i in dir(ft.Icons) if "FACE" in i])
print("Medical icons:", [i for i in dir(ft.Icons) if "MEDIC" in i or "HOSPITAL" in i])
