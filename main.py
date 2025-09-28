from fastapi import FastAPI
import threading

app = FastAPI()

patients = []
doctors = []
appointments = []


# -------- FastAPI Endpoints --------
@app.get("/patients")
def get_patients():
    return {"patients": patients}

@app.get("/doctors")
def get_doctors():
    return {"doctors": doctors}

@app.get("/appointments")
def get_appointments():
    return {"appointments": appointments}


# -------- Console Functions --------
def add_patients():
    name_input = input("Enter patient name: ")
    disease = input("Enter disease: ")
    gender = input("Enter gender: ")
    patients.append({
        "name": name_input,
        "disease": disease,
        "gender": gender
    })
    print("✅ Patient added successfully!\n")

def add_doctors():
    name_input = input("Enter doctor's name: ")
    speciality = input("Enter speciality: ")
    experience = int(input("Enter experience years: "))
    doctors.append({
        "name": name_input,
        "speciality": speciality,
        "experience": experience,
        "charges": experience * 500
    })
    print("✅ Doctor added successfully!\n")

def view_patient():
    if not patients:
        print("❌ No patients found.\n")
        return
    print("\n--- Patients List ---")
    for i, p in enumerate(patients, 1):
        print(f"{i}. {p['name']} | {p['disease']} | {p['gender']}")
    print()

def view_doctors():
    if not doctors:
        print("❌ No doctors found.\n")
        return
    print("\n--- Doctors List ---")
    for i, d in enumerate(doctors, 1):
        print(f"{i}. Dr. {d['name']} | {d['speciality']} | {d['experience']} yrs | Charges: {d['charges']}")
    print()

def add_appointments():
    if not patients or not doctors:
        print("❌ Service not available (add patients & doctors first)\n")
        return
    
    view_patient()
    patient_selection = int(input("Select patient number: ")) - 1
    
    view_doctors()
    doctor_selection = int(input("Select doctor number: ")) - 1

    if patient_selection < 0 or patient_selection >= len(patients):
        print("❌ Invalid patient selection.\n")
        return
    if doctor_selection < 0 or doctor_selection >= len(doctors):
        print("❌ Invalid doctor selection.\n")
        return

    if patients[patient_selection]["disease"].lower() == doctors[doctor_selection]["speciality"].lower():
        appointments.append({
            "patient": patients[patient_selection]['name'],
            "doctor": doctors[doctor_selection]['name'],
            "price": doctors[doctor_selection]['charges'],
        })
        print("✅ Appointment booked successfully!\n")
    else:
        print("❌ Appointment failed (wrong doctor for disease).\n")

def view_appointments():
    if not appointments:
        print("❌ No appointments found.\n")
        return
    
    print("\n--- All Appointments ---")
    for i, a in enumerate(appointments, 1):
        print(f"{i}. Patient: {a['patient']} | Doctor: {a['doctor']} | Charges: {a['price']}")
    print()


# -------- Menu System (Console) --------
def menu():
    while True:
        print("====== Clinic Management System ======")
        print("1. Add Patient")
        print("2. Add Doctor")
        print("3. View Patients")
        print("4. View Doctors")
        print("5. Book Appointment")
        print("6. View Appointments")
        print("7. Exit")
        
        choice = input("Enter your choice: ")
        print()

        if choice == "1":
            add_patients()
        elif choice == "2":
            add_doctors()
        elif choice == "3":
            view_patient()
        elif choice == "4":
            view_doctors()
        elif choice == "5":
            add_appointments()
        elif choice == "6":
            view_appointments()
        elif choice == "7":
            print("👋 Exiting... Goodbye!")
            break
        else:
            print("❌ Invalid choice, try again.\n")


def run_menu():
    menu()


threading.Thread(target=run_menu, daemon=True).start()
