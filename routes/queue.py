from flask import Blueprint, jsonify
from models import db, Queue

queue_bp = Blueprint('queue', __name__)


@queue_bp.route('/get_token/<int:patient_id>', methods=['GET'])
def get_token(patient_id):

    last = Queue.query.order_by(Queue.token_number.desc()).first()
    token = 1 if not last else last.token_number + 1

    new_entry = Queue(
        patient_id=patient_id,
        token_number=token,
        status="waiting"
    )

    db.session.add(new_entry)
    db.session.commit()

    return jsonify({"token_number": token})



@queue_bp.route('/queue', methods=['GET'])
def view_queue():

    queue = Queue.query.all()
    result = []

    for q in queue:
        result.append({
            "patient_id": q.patient_id,
            "token_number": q.token_number,
            "status": q.status
        })

    return jsonify(result)



@queue_bp.route('/complete/<int:token>', methods=['GET'])
def complete(token):

    q = Queue.query.filter_by(token_number=token).first()

    if q:
        q.status = "completed"
        db.session.commit()
        return jsonify({"message": "Completed"})
    
    return jsonify({"message": "Token not found"})
