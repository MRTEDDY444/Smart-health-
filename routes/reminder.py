from flask import Blueprint, jsonify
from models import db, Reminder

reminder_bp = Blueprint('reminder', __name__)


@reminder_bp.route('/add_reminder/<int:patient_id>/<medicine>/<time>', methods=['GET'])
def add_reminder(patient_id, medicine, time):

    reminder = Reminder(
        patient_id=patient_id,
        medicine_name=medicine,
        time=time
    )

    db.session.add(reminder)
    db.session.commit()

    return jsonify({"message": "Reminder added"})



@reminder_bp.route('/reminders', methods=['GET'])
def get_reminders():

    reminders = Reminder.query.all()
    result = []

    for r in reminders:
        result.append({
            "patient_id": r.patient_id,
            "medicine": r.medicine_name,
            "time": r.time
        })

    return jsonify(result)
