from flask import Blueprint, request, jsonify
from app.models.contact import Contact
from app.extension import db  

contact_bp = Blueprint('contact_bp', __name__, url_prefix='/api')

@contact_bp.route('/contacts', methods=['POST'])
def create_contact():
    data = request.get_json(silent=True)
    if not data:
        return jsonify({
            "message": "No contact is found"
        }), 400

    requirements = {
        "name",
        "contact",
    }
    
    for items in requirements:
        if not data.get(items) or not str(data.get(items)).strip():
            return jsonify({
                "message": f"{items} is required"
            }), 400

    name = data.get('name').strip()
    contact_val = str(data.get('contact')).strip()
    
    contact_exist = Contact.query.filter_by(contact=contact_val).first()
    if contact_exist:
        return jsonify({
            "message": "Contact already exists"
        }), 409 
        
    new_contact = Contact(
        name=name,
        contact=contact_val
    )
    
    try:
        db.session.add(new_contact)
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        return jsonify({
            "message": "Database error occurred", 
            "error": str(e)
        }), 500

    return jsonify({
        "message": "Contact created successfully"
    }), 201