from flask import Flask, request, render_template

app = Flask(__name__)

patients = []
queue = []
reminders = []


@app.route('/')
def home():
    return render_template("index.html")


@app.route('/add_patient', methods=['POST'])
def add_patient():
    name = request.form['name']
    age = request.form['age']
    problem = request.form['problem']

    patient = {
        "id": len(patients) + 1,
        "name": name,
        "age": age,
        "problem": problem
    }

    patients.append(patient)
    queue.append(patient)

    return render_template("patients.html", patients=patients)


@app.route('/patients')
def view_patients():
    return render_template("patients.html", patients=patients)


@app.route('/queue')
def view_queue():
    return render_template("queue.html", queue=queue)

@app.route('/token/<int:pid>')
def token(pid):
    for i, p in enumerate(queue):
        if p["id"] == pid:
            return f"<h2>Token Number: {i+1}</h2><a href='/'>Back</a>"
    return "Patient not found"

@app.route('/add_reminder', methods=['POST'])
def add_reminder():
    reminders.append({
        "patient_id": request.form['patient_id'],
        "medicine": request.form['medicine'],
        "time": request.form['time']
    })
    return render_template("reminders.html", reminders=reminders)

@app.route('/reminders')
def view_reminders():
    return render_template("reminders.html", reminders=reminders)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
