from flask import Flask, render_template, request, redirect, session

app = Flask(__name__)
app.secret_key = "smart-health-secret-key"

# Temporary demo users
USERS = {
    "user": "1234"
}

ADMINS = {
    "admin": "admin123"
}

# Demo data
patients = []
queue = []
reminders = []


# =========================
# LOGIN
# =========================

@app.route("/")
def login():
    return render_template("login.html")


@app.route("/login", methods=["POST"])
def do_login():

    username = request.form.get("username")
    password = request.form.get("password")
    role = request.form.get("role")

    if role == "user":

        if USERS.get(username) == password:
            session["username"] = username
            session["role"] = "user"
            return redirect("/user")

    elif role == "admin":

        if ADMINS.get(username) == password:
            session["username"] = username
            session["role"] = "admin"
            return redirect("/admin")

    return "Invalid username or password. <a href='/'>Try again</a>"


# =========================
# USER DASHBOARD
# =========================

@app.route("/user")
def user_dashboard():

    if session.get("role") != "user":
        return redirect("/")

    return render_template(
        "user_dashboard.html",
        username=session.get("username"),
        patients=patients,
        queue=queue,
        reminders=reminders
    )


# =========================
# ADMIN DASHBOARD
# =========================

@app.route("/admin")
def admin_dashboard():

    if session.get("role") != "admin":
        return redirect("/")

    return render_template(
        "admin_dashboard.html",
        patients=patients,
        queue=queue,
        reminders=reminders
    )


# =========================
# ADD PATIENT
# =========================

@app.route("/add_patient", methods=["POST"])
def add_patient():

    if session.get("role") != "admin":
        return redirect("/")

    name = request.form.get("name")
    age = request.form.get("age")
    problem = request.form.get("problem")

    patient_id = len(patients) + 1

    patient = {
        "id": patient_id,
        "name": name,
        "age": age,
        "problem": problem
    }

    patients.append(patient)

    # Automatically add patient to queue
    queue.append(patient)

    return redirect("/admin")


# =========================
# ADD REMINDER
# =========================

@app.route("/add_reminder", methods=["POST"])
def add_reminder():

    if session.get("role") != "admin":
        return redirect("/")

    patient_id = request.form.get("patient_id")
    medicine = request.form.get("medicine")
    time = request.form.get("time")

    reminders.append({
        "patient_id": patient_id,
        "medicine": medicine,
        "time": time
    })

    return redirect("/admin")


# =========================
# LOGOUT
# =========================

@app.route("/logout")
def logout():

    session.clear()

    return redirect("/")


# =========================
# RUN SERVER
# =========================

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )
