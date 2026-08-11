from flask import Blueprint, jsonify
from models import db, Patient

patient_bp = Blueprint('patient', __name__)


@patient_bp.route('/add_patient/<name>/<int:age>/<problem>', methods=['GET'])
def add_patient(name, age, problem):

    patient = Patient(
        name=name,
        age=age,
        problem=problem
    )

    db.session.add(patient)
    db.session.commit()

    return jsonify({"message": "Patient added successfully"})



@patient_bp.route('/patients', methods=['GET'])
def get_patients():
    patients = Patient.query.all()

    result = []
    for p in patients:
        result.append({
            "id": p.id,
            "name": p.name,
            "age": p.age,
            "problem": p.problem
        })

    return jsonify(result)
