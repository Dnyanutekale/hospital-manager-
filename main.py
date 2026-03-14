import flet as ft
from models.database import *
from utils.pdf_gen import generate_invoice
import datetime
import os

def main(page: ft.Page):
    page.title = "SmartCare Hospital Manager"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.window_width = 1200
    page.window_height = 800
    page.padding = 0
    page.spacing = 0
    
    # Initialize Database
    init_db()

    # Colors
    PRIMARY = "#2196F3"
    SECONDARY = "#FFFFFF"
    BG_LIGHT = "#F5F7FA"
    TEXT_MAIN = "#1A237E"
    ACCENT = "#FF9800"

    def toggle_theme(e):
        page.theme_mode = (
            ft.ThemeMode.DARK if page.theme_mode == ft.ThemeMode.LIGHT else ft.ThemeMode.LIGHT
        )
        theme_icon.icon = (
            ft.Icons.WB_SUNNY_OUTLINED if page.theme_mode == ft.ThemeMode.DARK else ft.Icons.DARK_MODE_OUTLINED
        )
        page.update()

    theme_icon = ft.IconButton(
        ft.Icons.DARK_MODE_OUTLINED,
        on_click=toggle_theme,
        tooltip="Toggle Day/Dark Mode"
    )

    def navigate(e):
        index = e.control.selected_index
        if index == 0:
            content_area.content = dashboard_view()
        elif index == 1:
            content_area.content = doctors_view()
        elif index == 2:
            content_area.content = patients_view()
        elif index == 3:
            content_area.content = staff_view()
        elif index == 4:
            content_area.content = appointments_view()
        elif index == 5:
            content_area.content = pharmacy_view()
        elif index == 6:
            content_area.content = ambulance_view()
        elif index == 7:
            content_area.content = blood_bank_view()
        elif index == 8:
            content_area.content = beauty_care_view()
        elif index == 9:
            content_area.content = billing_view()
        elif index == 10:
            content_area.content = visitors_view()
        elif index == 11:
            content_area.content = clinic_info_view()
        page.update()

    def clinic_info_view():
        feedback_list = get_all_feedback()
        
        def save_fb(e):
            if name_fb.value:
                add_feedback(name_fb.value, int(rate_fb.value), comm_fb.value, datetime.date.today().strftime("%Y-%m-%d"))
                name_fb.value = ""
                comm_fb.value = ""
                page.update()
                content_area.content = clinic_info_view()
                page.update()

        name_fb = ft.TextField(label="Your Name", border_radius=10)
        rate_fb = ft.Dropdown(label="Rating", options=[ft.dropdown.Option(str(i)) for i in range(1, 6)], border_radius=10)
        comm_fb = ft.TextField(label="Comment", multiline=True, border_radius=10)

        return ft.Column([
            ft.Text("Clinic Info & Feedback", size=32, weight=ft.FontWeight.BOLD, color=TEXT_MAIN),
            ft.Row([
                ft.Container(
                    content=ft.Column([
                        ft.Text("Contact Information", size=20, weight=ft.FontWeight.BOLD),
                        ft.ListTile(leading=ft.Icon(ft.Icons.LOCATION_ON, color=PRIMARY), title=ft.Text("123 Health Ave, Medical City")),
                        ft.ListTile(leading=ft.Icon(ft.Icons.PHONE, color=PRIMARY), title=ft.Text("+1 234 567 890")),
                        ft.ListTile(leading=ft.Icon(ft.Icons.EMAIL, color=PRIMARY), title=ft.Text("contact@smartcare.com")),
                        ft.Image(src="https://img.freepik.com/free-vector/hospital-building-concept-illustration_114360-8438.jpg", height=200, border_radius=10)
                    ], spacing=10),
                    bgcolor=SECONDARY, padding=20, border_radius=20, expand=True
                ),
                ft.Container(
                    content=ft.Column([
                        ft.Text("Submit Feedback", size=20, weight=ft.FontWeight.BOLD),
                        name_fb, rate_fb, comm_fb,
                        ft.FilledButton("Submit Feedback", on_click=save_fb, bgcolor=PRIMARY, color=SECONDARY)
                    ], spacing=10),
                    bgcolor=SECONDARY, padding=20, border_radius=20, expand=True
                )
            ], alignment=ft.MainAxisAlignment.START, spacing=20),
            ft.Text("Recent Feedback", size=24, weight=ft.FontWeight.BOLD),
            ft.Container(
                content=ft.ListView([
                    ft.ListTile(title=ft.Text(f"{f[1]} - {f[2]} Stars"), subtitle=ft.Text(f[3])) for f in feedback_list
                ], height=200),
                bgcolor=SECONDARY, border_radius=20, padding=10
            )
        ], scroll=ft.ScrollMode.ADAPTIVE)

    def beauty_care_view():
        def service_card(title, desc, price, img, gender="Neutral"):
            return ft.Container(
                content=ft.Column([
                    ft.Image(src=img, height=150, border_radius=10, fit=ft.BoxFit.COVER),
                    ft.Row([
                        ft.Text(title, weight=ft.FontWeight.BOLD, size=16),
                        ft.Container(ft.Text(gender, size=10, color=SECONDARY), bgcolor=PRIMARY if gender=="Male" else ft.Colors.PINK, padding=5, border_radius=5)
                    ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                    ft.Text(desc, size=12, color=ft.Colors.GREY_600),
                    ft.Text(price, color=PRIMARY, weight=ft.FontWeight.BOLD)
                ]), padding=15, bgcolor=SECONDARY, border_radius=15, width=220,
                shadow=ft.BoxShadow(blur_radius=5, color=ft.Colors.with_opacity(0.1, "black"))
            )

        beauty_content = ft.Container(expand=True)

        def set_beauty_section(gender):
            if gender == "Male":
                beauty_content.content = ft.Row([
                    service_card("Men's Facial", "Deep cleansing for men", "$40", "https://img.freepik.com/free-photo/man-getting-facial-mask-spa-salon_1150-14455.jpg", "Male"),
                    service_card("Hair Styling", "Professional hair cut & style", "$25", "https://img.freepik.com/free-photo/handsome-man-barbershop-shaving-beard_1150-13615.jpg", "Male"),
                    service_card("Body Massage", "Relaxing therapeutic massage", "$60", "https://img.freepik.com/free-photo/massage-treatment-at-spa_1150-14456.jpg", "Male")
                ], wrap=True, spacing=20, scroll=ft.ScrollMode.ADAPTIVE)
            else:
                beauty_content.content = ft.Row([
                    service_card("Bridal Makeup", "Full bridal beauty package", "$200", "https://img.freepik.com/free-photo/beautiful-girl-doing-makeup_1150-13619.jpg", "Female"),
                    service_card("Skin Treatment", "Anti-aging skin therapy", "$80", "https://img.freepik.com/free-photo/beautiful-woman-gets-skin-care-treatment-spa-salon_1150-13612.jpg", "Female"),
                    service_card("Spa & Hair", "Complete hair and spa ritual", "$100", "https://img.freepik.com/free-photo/wellness-concept-with-relaxed-woman_23-2148110542.jpg", "Female")
                ], wrap=True, spacing=20, scroll=ft.ScrollMode.ADAPTIVE)
            page.update()

        set_beauty_section("Male") # Default

        return ft.Column([
            ft.Text("Health & Beauty Hub", size=32, weight=ft.FontWeight.BOLD, color=TEXT_MAIN),
            ft.Row([
                ft.TextButton("Male Section", on_click=lambda _: set_beauty_section("Male")),
                ft.TextButton("Female Section", on_click=lambda _: set_beauty_section("Female")),
            ]),
            beauty_content
        ], scroll=ft.ScrollMode.ADAPTIVE, expand=True)

    def blood_bank_view():
        data = get_blood_bank()
        return ft.Column([
            ft.Text("Blood Bank Inventory", size=32, weight=ft.FontWeight.BOLD, color=TEXT_MAIN),
            ft.Row([
                ft.Container(
                    content=ft.Column([
                        ft.Text(b[1], size=24, weight=ft.FontWeight.BOLD, color=ft.Colors.RED),
                        ft.Text(f"{b[2]} Units", size=18)
                    ], alignment=ft.MainAxisAlignment.CENTER),
                    bgcolor=SECONDARY, border_radius=15, width=120, height=120, padding=10, border=ft.Border.all(2, ft.Colors.RED_100)
                ) for b in data
            ], wrap=True, spacing=20)
        ])

    def ambulance_view():
        data = get_ambulances()
        return ft.Column([
            ft.Row([
                ft.Text("Ambulance Terminal", size=32, weight=ft.FontWeight.BOLD, color=TEXT_MAIN),
                ft.FilledButton("Emergency Call", icon=ft.Icons.PHONE, bgcolor=ft.Colors.RED, color=SECONDARY)
            ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
            ft.DataTable(
                columns=[
                    ft.DataColumn(ft.Text("Vehicle No#")),
                    ft.DataColumn(ft.Text("Driver")),
                    ft.DataColumn(ft.Text("Contact")),
                    ft.DataColumn(ft.Text("Status")),
                ],
                rows=[
                    ft.DataRow(cells=[
                        ft.DataCell(ft.Text(a[1])),
                        ft.DataCell(ft.Text(a[2])),
                        ft.DataCell(ft.Text(a[3])),
                        ft.DataCell(ft.Text(a[4], color=ft.Colors.GREEN if a[4]=='Available' else ft.Colors.RED_600)),
                    ]) for a in data
                ]
            )
        ])

    def staff_view():
        staff = get_all_staff()
        
        def show_add_staff(e):
            name = ft.TextField(label="Staff Name")
            role = ft.Dropdown(label="Role", options=[ft.dropdown.Option("Nurse"), ft.dropdown.Option("Ward Boy"), ft.dropdown.Option("Lab Assistant")])
            
            def save_st(e):
                if name.value:
                    add_staff(name.value, role.value, "9998887770", "Morning", "")
                    page.dialog.open = False
                    page.update()
                    content_area.content = staff_view()
                    page.update()

            modal = ft.AlertDialog(title=ft.Text("Add Medical Staff"), content=ft.Column([name, role], height=180),
                                   actions=[ft.FilledButton("Save", on_click=save_st)])
            page.dialog = modal
            modal.open = True
            page.update()

        return ft.Column([
            ft.Row([
                ft.Text("Medical Staff Hub", size=32, weight=ft.FontWeight.BOLD, color=TEXT_MAIN),
                ft.FilledButton("Register Staff", icon=ft.Icons.PEOPLE, on_click=show_add_staff)
            ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
            ft.GridView(
                expand=True, runs_count=5, max_extent=300, child_aspect_ratio=1.0, spacing=20,
                controls=[
                    ft.Container(
                        content=ft.Column([
                            ft.CircleAvatar(content=ft.Icon(ft.Icons.PERSON), radius=40),
                            ft.Text(s[1], weight=ft.FontWeight.BOLD),
                            ft.Text(s[2], color=PRIMARY),
                            ft.Text(f"Shift: {s[4]}", size=12)
                        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER),
                        bgcolor=SECONDARY, padding=20, border_radius=20
                    ) for s in staff
                ]
            )
        ])

    def visitors_view():
        visitors = get_all_visitors()
        patients = get_all_patients()
        
        def show_add_visitor(e):
            name = ft.TextField(label="Visitor Name")
            p_drop = ft.Dropdown(label="Visiting Patient", options=[ft.dropdown.Option(str(p[0]), p[1]) for p in patients])
            
            def save_v(e):
                if name.value:
                    add_visitor(name.value, int(p_drop.value or 0), "Unknown", "10:00 AM", f"PASS-{datetime.datetime.now().microsecond}")
                    modal.open = False
                    content_area.content = visitors_view()
                    page.update()
            
            modal = ft.AlertDialog(title=ft.Text("New Visitor Pass"), content=ft.Column([name, p_drop], height=180),
                                   actions=[ft.FilledButton("Generate Pass", on_click=save_v)])
            page.dialog = modal
            modal.open = True
            page.update()

        return ft.Column([
            ft.Row([
                ft.Text("Visitor Management", size=32, weight=ft.FontWeight.BOLD, color=TEXT_MAIN),
                ft.FilledButton("New Visitor Pass", icon=ft.Icons.PERSON_ADD, bgcolor=PRIMARY, color=SECONDARY, on_click=show_add_visitor)
            ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
            ft.Container(
                content=ft.DataTable(
                    columns=[ft.DataColumn(ft.Text("Visitor")), ft.DataColumn(ft.Text("Patient")), ft.DataColumn(ft.Text("Relation")), ft.DataColumn(ft.Text("Pass ID"))],
                    rows=[ft.DataRow(cells=[ft.DataCell(ft.Text(v[1])), ft.DataCell(ft.Text(str(v[2]))), ft.DataCell(ft.Text(v[3])), ft.DataCell(ft.Text(v[6]))]) for v in visitors]
                ), bgcolor=SECONDARY, padding=20, border_radius=20, expand=True
            )
        ], spacing=20, expand=True)

    def pharmacy_view():
        medicines = get_all_medicines()
        
        def show_add_med_modal(e):
            name = ft.TextField(label="Medicine Name", border_radius=10)
            stock = ft.TextField(label="Stock Quantity", border_radius=10)
            price = ft.TextField(label="Price per Unit", border_radius=10)
            
            def save_med(e):
                if name.value:
                    add_medicine(name.value, int(stock.value or 0), "2026-12", float(price.value or 0), "GenMed")
                    modal.open = False
                    content_area.content = pharmacy_view()
                    page.update()

            modal = ft.AlertDialog(
                title=ft.Text("Add New Inventory"),
                content=ft.Column([name, stock, price], height=240),
                actions=[
                    ft.TextButton("Cancel", on_click=lambda _: setattr(modal, "open", False)),
                    ft.FilledButton("Save", on_click=save_med, bgcolor=PRIMARY, color=SECONDARY)
                ]
            )
            page.dialog = modal
            modal.open = True
            page.update()

        return ft.Column([
            ft.Row([
                ft.Text("Pharmacy Inventory", size=32, weight=ft.FontWeight.BOLD, color=TEXT_MAIN),
                ft.FilledButton("Add Medicine", icon=ft.Icons.ADD, bgcolor=PRIMARY, color=SECONDARY, on_click=show_add_med_modal)
            ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
            ft.Container(
                content=ft.DataTable(
                    columns=[
                        ft.DataColumn(ft.Text("Medicine")),
                        ft.DataColumn(ft.Text("Stock")),
                        ft.DataColumn(ft.Text("Price")),
                        ft.DataColumn(ft.Text("Supplier")),
                        ft.DataColumn(ft.Text("Alert")),
                    ],
                    rows=[
                        ft.DataRow(cells=[
                            ft.DataCell(ft.Text(m[1])),
                            ft.DataCell(ft.Text(str(m[2]))),
                            ft.DataCell(ft.Text(f"${m[4]}")),
                            ft.DataCell(ft.Text(m[5])),
                            ft.DataCell(ft.Icon(ft.Icons.WARNING, color=ft.Colors.RED) if m[2] < 10 else ft.Icon(ft.Icons.CHECK_CIRCLE, color=ft.Colors.GREEN))
                        ]) for m in medicines
                    ],
                ),
                bgcolor=SECONDARY, padding=20, border_radius=20, expand=True
            )
        ], spacing=20, expand=True)

    def billing_view():
        patients = get_all_patients()
        
        # Local state for builder
        sel_patient = ft.Dropdown(label="Select Patient", expand=True, options=[ft.dropdown.Option(str(p[0]), p[1]) for p in patients])
        consult_input = ft.TextField(label="Consultation Fee", value="50", prefix=ft.Text("$"), expand=True)
        med_input = ft.TextField(label="Medicine Charges", value="0", prefix=ft.Text("$"), expand=True)
        lab_input = ft.TextField(label="Lab Charges", value="0", prefix=ft.Text("$"), expand=True)
        room_input = ft.TextField(label="Room Charges", value="0", prefix=ft.Text("$"), expand=True)
        
        total_text = ft.Text("$50.00", size=30, weight=ft.FontWeight.BOLD, color=PRIMARY)

        def update_total(e):
            try:
                t = float(consult_input.value or 0) + float(med_input.value or 0) + float(lab_input.value or 0) + float(room_input.value or 0)
                total_text.value = f"${t:.2f}"
                page.update()
            except: pass

        for inp in [consult_input, med_input, lab_input, room_input]:
            inp.on_change = update_total

        def handle_generate_bill(e):
            if not sel_patient.value: return
            p_name = next(p[1] for p in patients if str(p[0]) == sel_patient.value)
            t = float(consult_input.value or 0) + float(med_input.value or 0) + float(lab_input.value or 0) + float(room_input.value or 0)
            
            fname = generate_invoice("001", p_name, float(consult_input.value), float(med_input.value), float(lab_input.value), float(room_input.value), t)
            
            page.snack_bar = ft.SnackBar(ft.Text(f"Invoice saved as {fname}!"), open=True)
            page.update()

        return ft.Column([
            ft.Text("Patient Billing Terminal", size=32, weight=ft.FontWeight.BOLD, color=TEXT_MAIN),
            ft.Row([
                ft.Container(
                    content=ft.Column([
                        ft.Text("Bill Configuration", size=20, weight=ft.FontWeight.BOLD),
                        sel_patient,
                        ft.Row([consult_input, med_input]),
                        ft.Row([lab_input, room_input]),
                        ft.Divider(),
                        ft.Row([
                            ft.Text("Total Amount Due:", size=18),
                            total_text
                        ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                        ft.FilledButton("Generate & Download PDF Invoice", 
                                         icon=ft.Icons.PICTURE_AS_PDF, 
                                         height=60, 
                                         bgcolor=PRIMARY, 
                                         color=SECONDARY,
                                         on_click=handle_generate_bill)
                    ], spacing=20),
                    bgcolor=SECONDARY, padding=30, border_radius=20, expand=True
                ),
                ft.Container(
                    content=ft.Column([
                        ft.Text("Billing Guidelines", size=20, weight=ft.FontWeight.BOLD),
                        ft.Text("• Verify all charges before generating.", color=ft.Colors.GREY_700),
                        ft.Text("• Insurance claims are processed separately.", color=ft.Colors.GREY_700),
                        ft.Text("• PDF invoices are stored in the app root.", color=ft.Colors.GREY_700),
                        ft.Image(src="https://cdn-icons-png.flaticon.com/512/3231/3231508.png", width=200)
                    ], spacing=15),
                    bgcolor=SECONDARY, padding=30, border_radius=20, width=350
                )
            ], spacing=20, expand=True)
        ], spacing=20, expand=True)

    def stat_card(label, value, icon, color):
        return ft.Container(
            content=ft.Column([
                ft.Icon(icon, size=30, color=color),
                ft.Text(value, size=28, weight=ft.FontWeight.BOLD),
                ft.Text(label, size=14, color=ft.Colors.GREY_700),
            ], spacing=5),
            bgcolor=SECONDARY,
            padding=20,
            border_radius=15,
            width=240,
            shadow=ft.BoxShadow(blur_radius=10, color=ft.Colors.with_opacity(0.1, "black"))
        )

    def dashboard_view():
        doctors = get_all_doctors()
        patients = get_all_patients()
        
        return ft.Column([
            ft.Row([
                ft.Column([
                    ft.Text("SmartCare Terminal", size=36, weight=ft.FontWeight.BOLD, color=TEXT_MAIN),
                    ft.Text(f"Hospital Management Status | {datetime.date.today().strftime('%B %d, %Y')}", size=16, color=ft.Colors.GREY_600),
                ]),
                ft.Row([
                    ft.IconButton(ft.Icons.EMERGENCY, icon_color=ft.Colors.RED, icon_size=34, tooltip="Emergency Alert"),
                    ft.IconButton(ft.Icons.NOTIFICATIONS_OUTLINED, icon_color=PRIMARY)
                ])
            ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
            ft.Divider(height=30, color="transparent"),
            ft.Row([
                stat_card("Total Patients", str(len(patients)), ft.Icons.PEOPLE, PRIMARY),
                stat_card("On-Call Staff", str(len(get_all_staff()) + len(doctors)), ft.Icons.LOCAL_HOSPITAL, ft.Colors.AMBER),
                stat_card("Blood Supply", "80 Units", ft.Icons.BLOODTYPE, ft.Colors.RED),
                stat_card("Ambulances", "Active", ft.Icons.AIRPORT_SHUTTLE, ft.Colors.GREEN),
            ], spacing=20, wrap=True),
            ft.Divider(height=40, color="transparent"),
            ft.Text("Patient Overview", size=24, weight=ft.FontWeight.BOLD, color=TEXT_MAIN),
            ft.Container(
                content=ft.DataTable(
                    columns=[
                        ft.DataColumn(ft.Text("ID")),
                        ft.DataColumn(ft.Text("Patient Name")),
                        ft.DataColumn(ft.Text("Condition")),
                        ft.DataColumn(ft.Text("Status")),
                    ],
                    rows=[
                        ft.DataRow(cells=[ft.DataCell(ft.Text(str(p[0]))), ft.DataCell(ft.Text(p[1])), ft.DataCell(ft.Text(p[8])), ft.DataCell(ft.Text(p[12]))]) for p in patients[:5]
                    ] if patients else [ft.DataRow(cells=[ft.DataCell(ft.Text("-")), ft.DataCell(ft.Text("No data")), ft.DataCell(ft.Text("-")), ft.DataCell(ft.Text("-"))])],
                ),
                padding=20, border_radius=15, bgcolor=SECONDARY, expand=True
            )
        ], scroll=ft.ScrollMode.ADAPTIVE, expand=True)

    def doctors_view():
        doctors = get_all_doctors()
        
        def show_add_doctor_modal(e):
            name_input = ft.TextField(label="Doctor Name", border_radius=10)
            spec_input = ft.TextField(label="Specialization", border_radius=10)
            degree_input = ft.Dropdown(label="Degree", options=[ft.dropdown.Option("MBBS"), ft.dropdown.Option("MD"), ft.dropdown.Option("DM"), ft.dropdown.Option("MS")], border_radius=10)
            
            def save_doctor(e):
                if name_input.value:
                    # updating helper signature might be needed if update_db was updated
                    add_doctor(name_input.value, spec_input.value, "MBBS, " + (degree_input.value or ""), 5, "000", "09-05", 500)
                    modal.open = False
                    content_area.content = doctors_view()
                    page.update()

            modal = ft.AlertDialog(
                title=ft.Text("Register New Doctor"),
                content=ft.Column([name_input, degree_input, spec_input], height=240),
                actions=[
                    ft.TextButton("Cancel", on_click=lambda _: setattr(modal, "open", False)),
                    ft.FilledButton("Register", on_click=save_doctor, bgcolor=PRIMARY, color=SECONDARY)
                ]
            )
            page.dialog = modal
            modal.open = True
            page.update()

        return ft.Column([
            ft.Row([
                ft.Text("Medical Professionals", size=32, weight=ft.FontWeight.BOLD, color=TEXT_MAIN),
                ft.FilledButton("Add Doctor", icon=ft.Icons.ADD, bgcolor=PRIMARY, color=SECONDARY, on_click=show_add_doctor_modal)
            ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
            ft.Container(
                content=ft.DataTable(
                    columns=[
                        ft.DataColumn(ft.Text("Photo")),
                        ft.DataColumn(ft.Text("Doctor Name")),
                        ft.DataColumn(ft.Text("Degree")),
                        ft.DataColumn(ft.Text("Specialization")),
                        ft.DataColumn(ft.Text("Timing")),
                        ft.DataColumn(ft.Text("Fees")),
                        ft.DataColumn(ft.Text("Status")),
                    ],
                    rows=[
                        ft.DataRow(cells=[
                            ft.DataCell(ft.CircleAvatar(foreground_image_src="https://img.freepik.com/free-photo/doctor-offering-medical-teleconsultation_23-2149329007.jpg", radius=20)),
                            ft.DataCell(ft.Text(d[1])),
                            ft.DataCell(ft.Text(d[9])),
                            ft.DataCell(ft.Text(d[2])),
                            ft.DataCell(ft.Text(d[6])),
                            ft.DataCell(ft.Text(f"${d[7]}")),
                            ft.DataCell(ft.Container(ft.Text(d[8], color=ft.Colors.GREEN if d[8]=='Available' else ft.Colors.RED), padding=5))
                        ]) for d in doctors
                    ],
                ),
                bgcolor=SECONDARY, padding=20, border_radius=20, expand=True
            )
        ], spacing=20, expand=True)

    def patients_view():
        patients = get_all_patients()
        doctors = get_all_doctors()

        def show_add_patient_modal(e):
            name_input = ft.TextField(label="Full Name", border_radius=10)
            age_input = ft.TextField(label="Age", border_radius=10)
            gender_drop = ft.Dropdown(label="Gender", options=[ft.dropdown.Option("Male"), ft.dropdown.Option("Female"), ft.dropdown.Option("Other")], border_radius=10)
            history_input = ft.TextField(label="Medical History", multiline=True, border_radius=10)
            doctor_dropdown = ft.Dropdown(label="Assign Doctor", border_radius=10, 
                                          options=[ft.dropdown.Option(str(d[0]), d[1]) for d in doctors])
            
            def save_patient(e):
                if name_input.value:
                    add_patient(name_input.value, int(age_input.value or 0), gender_drop.value, "N/A", "000", "N/A", "000", "Checkup", doctor_dropdown.value, datetime.date.today().strftime("%Y-%m-%d"), history_input.value)
                    modal.open = False
                    content_area.content = patients_view()
                    page.update()

            modal = ft.AlertDialog(
                title=ft.Text("Admit New Patient"),
                content=ft.Column([name_input, ft.Row([age_input, gender_drop]), history_input, doctor_dropdown], height=400, scroll=ft.ScrollMode.ADAPTIVE),
                actions=[
                    ft.TextButton("Cancel", on_click=lambda _: setattr(modal, "open", False)),
                    ft.FilledButton("Admit Patient", on_click=save_patient, bgcolor=PRIMARY, color=ft.Colors.WHITE)
                ]
            )
            page.dialog = modal
            modal.open = True
            page.update()

        return ft.Column([
            ft.Row([
                ft.Text("Patients Registry", size=32, weight=ft.FontWeight.BOLD, color=TEXT_MAIN),
                ft.FilledButton("Admit Patient", icon=ft.Icons.ADD, bgcolor=PRIMARY, color=SECONDARY, on_click=show_add_patient_modal)
            ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
            ft.Row([
                ft.TextField(hint_text="Search patients...", expand=True, border_radius=10, prefix_icon=ft.Icons.SEARCH, bgcolor=SECONDARY),
                ft.IconButton(ft.Icons.FILTER_LIST, bgcolor=SECONDARY)
            ]),
            ft.Container(
                content=ft.DataTable(
                    columns=[
                        ft.DataColumn(ft.Text("Patient Name")),
                        ft.DataColumn(ft.Text("Age / Gender")),
                        ft.DataColumn(ft.Text("Disease")),
                        ft.DataColumn(ft.Text("Medical History")),
                        ft.DataColumn(ft.Text("Status")),
                    ],
                    rows=[
                        ft.DataRow(cells=[
                            ft.DataCell(ft.Text(p[1])),
                            ft.DataCell(ft.Text(f"{p[2]} / {p[3]}")),
                            ft.DataCell(ft.Text(p[8])),
                            ft.DataCell(ft.Text(p[11] or "None")),
                            ft.DataCell(ft.Text(p[12]))
                        ]) for p in patients
                    ],
                ),
                bgcolor=SECONDARY, padding=20, border_radius=20, expand=True
            )
        ], spacing=20, expand=True)

    def appointments_view():
        doctors = get_all_doctors()
        
        # AI Logic
        symptoms_map = {
            "chest pain": "Cardiologist",
            "headache": "Neurologist",
            "fever": "General Physician",
            "fracture": "Orthopedist",
            "stomach ache": "Gastroenterologist"
        }

        symptom_input = ft.TextField(label="Describe Symptoms (e.g., chest pain)", border_radius=10, expand=True)
        ai_suggestion = ft.Text("AI Suggestion: N/A", color=ft.Colors.BLUE_700, weight=ft.FontWeight.BOLD)

        def check_symptoms(e):
            val = symptom_input.value.lower()
            suggested = "General Physician"
            for s, dept in symptoms_map.items():
                if s in val:
                    suggested = dept
                    break
            
            # Find doctor in that dept
            match = next((d[1] for d in doctors if suggested.lower() in d[2].lower()), "Any General Physician")
            ai_suggestion.value = f"AI Suggested Dept: {suggested} | Recommended: {match}"
            page.update()

        symptom_input.on_change = check_symptoms

        return ft.Column([
            ft.Text("Appointment Scheduler", size=32, weight=ft.FontWeight.BOLD, color=TEXT_MAIN),
            ft.Row([
                ft.Container(
                    content=ft.Column([
                        ft.Text("Smart Appointment Booking", size=20, weight=ft.FontWeight.BOLD),
                        ft.Row([symptom_input, ft.IconButton(ft.Icons.AUTO_AWESOME, on_click=check_symptoms)]),
                        ai_suggestion,
                        ft.Divider(),
                        ft.TextField(label="Patient Name", border_radius=10),
                        ft.Row([
                           ft.Dropdown(label="Assigned Doctor", expand=True, options=[ft.dropdown.Option(d[1]) for d in doctors]),
                           ft.TextField(label="Date", hint_text="YYYY-MM-DD", width=200)
                        ]),
                        ft.FilledButton("Confirm Appointment", width=400, bgcolor=PRIMARY, color=SECONDARY)
                    ], spacing=15),
                    bgcolor=SECONDARY, padding=30, border_radius=20, expand=True
                ),
                ft.Container(
                    content=ft.Column([
                        ft.Text("Today's Schedule", size=20, weight=ft.FontWeight.BOLD),
                        ft.ListTile(leading=ft.Icon(ft.Icons.ACCESS_TIME), title=ft.Text("10:30 AM - John Smith"), subtitle=ft.Text("Dr. Arvind Sharma")),
                        ft.ListTile(leading=ft.Icon(ft.Icons.ACCESS_TIME), title=ft.Text("11:15 AM - Jane Doe"), subtitle=ft.Text("Dr. Preeti Verma")),
                        ft.Divider(),
                        ft.Text("Room Availability", color=ft.Colors.GREY_600),
                        ft.ProgressBar(value=0.7, color=PRIMARY, bgcolor=BG_LIGHT),
                        ft.Text("70% Occupancy", size=12)
                    ], spacing=10),
                    bgcolor=SECONDARY, padding=30, border_radius=20, width=400
                )
            ], spacing=20, expand=True)
        ], spacing=20, expand=True)

    # Sidebar
    sidebar = ft.NavigationRail(
        selected_index=0,
        label_type=ft.NavigationRailLabelType.ALL,
        min_width=100,
        min_extended_width=200,
        leading=ft.Column([
            ft.Container(
                content=ft.Image(src="https://cdn-icons-png.flaticon.com/512/883/883356.png", width=50),
                padding=ft.padding.Padding(top=20, bottom=10)
            ),
            theme_icon
        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER),
        group_alignment=-0.9,
        destinations=[
            ft.NavigationRailDestination(icon=ft.Icons.DASHBOARD, selected_icon=ft.Icons.DASHBOARD, label="Dashboard"),
            ft.NavigationRailDestination(icon=ft.Icons.LOCAL_HOSPITAL, selected_icon=ft.Icons.LOCAL_HOSPITAL, label="Doctors"),
            ft.NavigationRailDestination(icon=ft.Icons.PEOPLE, selected_icon=ft.Icons.PEOPLE, label="Patients"),
            ft.NavigationRailDestination(icon=ft.Icons.PEOPLE_ALT, selected_icon=ft.Icons.PEOPLE_ALT, label="Staff"),
            ft.NavigationRailDestination(icon=ft.Icons.CALENDAR_MONTH, selected_icon=ft.Icons.CALENDAR_MONTH, label="Appointments"),
            ft.NavigationRailDestination(icon=ft.Icons.MEDICATION, selected_icon=ft.Icons.MEDICATION, label="Pharmacy"),
            ft.NavigationRailDestination(icon=ft.Icons.AIRPORT_SHUTTLE, selected_icon=ft.Icons.AIRPORT_SHUTTLE, label="Ambulance"),
            ft.NavigationRailDestination(icon=ft.Icons.BLOODTYPE, selected_icon=ft.Icons.BLOODTYPE, label="Blood Bank"),
            ft.NavigationRailDestination(icon=ft.Icons.FACE, selected_icon=ft.Icons.FACE, label="Beauty Care"),
            ft.NavigationRailDestination(icon=ft.Icons.RECEIPT_LONG, selected_icon=ft.Icons.RECEIPT_LONG, label="Billing"),
            ft.NavigationRailDestination(icon=ft.Icons.PEOPLE_OUTLINE, selected_icon=ft.Icons.PEOPLE, label="Visitors"),
            ft.NavigationRailDestination(icon=ft.Icons.INFO_OUTLINE, selected_icon=ft.Icons.INFO, label="Clinic Info"),
        ],
        on_change=navigate,
        bgcolor=SECONDARY,
    )

    content_area = ft.Container(
        content=dashboard_view(),
        expand=True,
        padding=40,
        bgcolor=BG_LIGHT
    )

    page.add(
        ft.Row([
            sidebar,
            ft.VerticalDivider(width=1, color=ft.Colors.GREY_200),
            content_area
        ], expand=True)
    )

if __name__ == "__main__":
    ft.run(main)
