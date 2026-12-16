from app.models.message import Message
from flask import Blueprint, jsonify, request
from app.extension import db


message_bp = Blueprint('message_bp', __name__, url_prefix='/api')

@message_bp.route('/messages', methods=['POST'])
def create_message():
    data = request.get_json(silent=True)
    if not data:
        return jsonify({
            "message": "No message data provided"
        }), 400

    requirements = {
        "sender_id",
        "recipient_id",
        "content",
        "time_stamp",
        "status"
    }
    
    for item in requirements:
        if not data.get(item) or not str(data.get(item)).strip():
            return jsonify({
                "message": f"{item} is required"
            }), 400

    new_message = Message(
        sender_id=data.get('sender_id').strip(),
        recipient_id=data.get('recipient_id').strip(),
        content=data.get('content').strip(),
        time_stamp=data.get('time_stamp').strip(),
        status=data.get('status').strip()
    )
    
    try:
        db.session.add(new_message)
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        return jsonify({
            "message": "Database error occurred", 
            "error": str(e)
        }), 500

    return jsonify({
        "message": "Message created successfully"
    }), 201