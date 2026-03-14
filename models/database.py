import sqlite3
import os

DB_NAME = "hospital_manager.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    # Doctors Table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS doctors (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            specialization TEXT,
            qualification TEXT,
            experience INTEGER,
            contact TEXT,
            timings TEXT,
            fees REAL,
            status TEXT DEFAULT 'Available',
            degree TEXT DEFAULT 'MBBS',
            img_url TEXT
        )
    ''')

    # Migration for existing doctors table (simple approach)
    try:
        cursor.execute("ALTER TABLE doctors ADD COLUMN degree TEXT DEFAULT 'MBBS'")
        cursor.execute("ALTER TABLE doctors ADD COLUMN img_url TEXT")
    except: pass

    # Patients Table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS patients (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER,
            gender TEXT,
            blood_group TEXT,
            contact TEXT,
            address TEXT,
            emergency_contact TEXT,
            disease TEXT,
            assigned_doctor_id INTEGER,
            admission_date TEXT,
            discharge_date TEXT,
            medical_history TEXT,
            status TEXT DEFAULT 'Admitted',
            FOREIGN KEY (assigned_doctor_id) REFERENCES doctors (id)
        )
    ''')

    try:
        cursor.execute("ALTER TABLE patients ADD COLUMN medical_history TEXT")
    except: pass

    # Appointments Table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS appointments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            patient_id INTEGER,
            doctor_id INTEGER,
            date TEXT,
            time TEXT,
            status TEXT DEFAULT 'Pending',
            FOREIGN KEY (patient_id) REFERENCES patients (id),
            FOREIGN KEY (doctor_id) REFERENCES doctors (id)
        )
    ''')

    # Visitors Table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS visitors (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            patient_id INTEGER,
            relation TEXT,
            entry_time TEXT,
            exit_time TEXT,
            pass_id TEXT,
            FOREIGN KEY (patient_id) REFERENCES patients (id)
        )
    ''')

    # Pharmacy Table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS pharmacy (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            medicine_name TEXT NOT NULL,
            stock INTEGER,
            expiry_date TEXT,
            price REAL,
            supplier TEXT
        )
    ''')

    # Billing Table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS billing (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            patient_id INTEGER,
            consultation_fee REAL,
            medicine_charges REAL,
            lab_charges REAL,
            room_charges REAL,
            total REAL,
            date TEXT,
            FOREIGN KEY (patient_id) REFERENCES patients (id)
        )
    ''')

    # Staff Table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS staff (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            role TEXT,
            contact TEXT,
            shift TEXT,
            img_url TEXT
        )
    ''')

    # Ambulance Table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS ambulance (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            vehicle_no TEXT NOT NULL,
            driver_name TEXT,
            contact TEXT,
            status TEXT DEFAULT 'Available'
        )
    ''')

    # Blood Bank Table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS blood_bank (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            blood_group TEXT UNIQUE,
            units INTEGER DEFAULT 0
        )
    ''')

    # Feedback Table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS feedback (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            patient_name TEXT,
            rating INTEGER,
            comment TEXT,
            date TEXT
        )
    ''')

    # Mock Data for initial testing
    cursor.execute("SELECT COUNT(*) FROM doctors")
    if cursor.fetchone()[0] == 0:
        cursor.execute("INSERT INTO doctors (name, specialization, qualification, experience, contact, timings, fees, degree) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                       ("Dr. Arvind Sharma", "Cardiologist", "MBBS, MD", 15, "9876543210", "10:00 AM - 04:00 PM", 1000.0, "MD"))
        cursor.execute("INSERT INTO doctors (name, specialization, qualification, experience, contact, timings, fees, degree) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                       ("Dr. Preeti Verma", "Neurologist", "MBBS, DM", 12, "9876543211", "09:00 AM - 01:00 PM", 1200.0, "DM"))

    cursor.execute("SELECT COUNT(*) FROM staff")
    if cursor.fetchone()[0] == 0:
        cursor.execute("INSERT INTO staff (name, role, contact, shift) VALUES (?, ?, ?, ?)", ("Sister Mary", "Nurse", "9000000001", "Morning"))
        cursor.execute("INSERT INTO staff (name, role, contact, shift) VALUES (?, ?, ?, ?)", ("John Doe", "Ward Boy", "9000000002", "Night"))

    cursor.execute("SELECT COUNT(*) FROM ambulance")
    if cursor.fetchone()[0] == 0:
        cursor.execute("INSERT INTO ambulance (vehicle_no, driver_name, contact) VALUES (?, ?, ?)", ("MH-12-AB-1234", "Suresh Kumar", "8000000001"))
    
    cursor.execute("SELECT COUNT(*) FROM blood_bank")
    if cursor.fetchone()[0] == 0:
        for bg in ["A+", "A-", "B+", "B-", "O+", "O-", "AB+", "AB-"]:
            cursor.execute("INSERT OR IGNORE INTO blood_bank (blood_group, units) VALUES (?, ?)", (bg, 10))

    conn.commit()
    conn.close()

def get_db_connection():
    return sqlite3.connect(DB_NAME)

def get_all_doctors():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM doctors")
    doctors = cursor.fetchall()
    conn.close()
    return doctors

def get_all_patients():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM patients")
    patients = cursor.fetchall()
    conn.close()
    return patients

def add_doctor(name, specialization, qualification, experience, contact, timings, fees):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO doctors (name, specialization, qualification, experience, contact, timings, fees) VALUES (?, ?, ?, ?, ?, ?, ?)",
                   (name, specialization, qualification, experience, contact, timings, fees))
    conn.commit()
    conn.close()

def add_patient(name, age, gender, blood_group, contact, address, emergency_contact, disease, doctor_id, admission_date, medical_history="None"):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO patients (name, age, gender, blood_group, contact, address, emergency_contact, disease, assigned_doctor_id, admission_date, medical_history) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                   (name, age, gender, blood_group, contact, address, emergency_contact, disease, doctor_id, admission_date, medical_history))
    conn.commit()
    conn.close()

def get_all_medicines():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM pharmacy")
    medicines = cursor.fetchall()
    conn.close()
    return medicines

def add_medicine(name, stock, expiry, price, supplier):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO pharmacy (medicine_name, stock, expiry_date, price, supplier) VALUES (?, ?, ?, ?, ?)",
                   (name, stock, expiry, price, supplier))
    conn.commit()
    conn.close()

def get_all_visitors():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM visitors")
    visitors = cursor.fetchall()
    conn.close()
    return visitors

def add_visitor(name, patient_id, relation, entry_time, pass_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO visitors (name, patient_id, relation, entry_time, pass_id) VALUES (?, ?, ?, ?, ?)",
                   (name, patient_id, relation, entry_time, pass_id))
    conn.commit()
    conn.close()

def get_all_staff():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM staff")
    data = cursor.fetchall()
    conn.close()
    return data

def add_staff(name, role, contact, shift, img_url):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO staff (name, role, contact, shift, img_url) VALUES (?, ?, ?, ?, ?)",
                   (name, role, contact, shift, img_url))
    conn.commit()
    conn.close()

def get_ambulances():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM ambulance")
    data = cursor.fetchall()
    conn.close()
    return data

def get_blood_bank():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM blood_bank")
    data = cursor.fetchall()
    conn.close()
    return data

def add_feedback(name, rating, comment, date):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO feedback (patient_name, rating, comment, date) VALUES (?, ?, ?, ?)",
                   (name, rating, comment, date))
    conn.commit()
    conn.close()

def get_all_feedback():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM feedback")
    data = cursor.fetchall()
    conn.close()
    return data
