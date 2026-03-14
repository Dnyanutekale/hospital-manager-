import flet as ft
icons_to_check = [
    "LOCAL_HOSPITAL", "PEOPLE", "PEOPLE_ALT", "CALENDAR_MONTH", 
    "MEDICATION", "BLOODTYPE", "FACE", "RECEIPT_LONG", 
    "PEOPLE_OUTLINE", "INFO_OUTLINE", "AIRPORT_SHUTTLE",
    "SEARCH", "FILTER_LIST", "ADD", "AUTO_AWESOME", "ACCESS_TIME",
    "LOCATION_ON", "PHONE", "EMAIL", "NOTIFICATIONS_OUTLINED",
    "EMERGENCY", "ATTACH_MONEY", "DASHBOARD"
]
available = dir(ft.Icons)
for icon in icons_to_check:
    if icon not in available:
        print(f"Icon {icon} NOT available")
    else:
        print(f"Icon {icon} OK")
