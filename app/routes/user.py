from flask import Blueprint, request, jsonify
from app.models.user import User
from werkzeug.security import generate_password_hash
from app.extension import db  

user_bp=Blueprint('user_bp', __name__, url_prefix='/api')

@user_bp.route('/register', methods=['POST'])
def register_user():
    data = request.get_json()
    if not data:
        return jsonify({
            "message": "No data provided"
        }), 400
    name=data.get('name')
    country=data.get('country')
    contact=data.get('contact')
    password=data.get('password')
    
    requirements={
        "name",
        "contact",
        "country",
        "password"
    }
    for items in requirements:
        if items not in data:
            return jsonify({
                "message": f"{items} is required"
            })
            
    user_exist =User.query.filter_by(
        contact=contact
        ).first()
    if user_exist:
        return jsonify({
            "message": "contact already exists"
            })
    if len(password) <8:
        return jsonify({
            "message": "Password must be at least 8 characters long"
        })
        
    try:
        hash_password=generate_password_hash(password)
        
        user=User(
            name=name, 
            contact=contact, 
            country=country,
            password=hash_password
            )
        db.session.add(user)
        db.session.commit()
        
        return jsonify({
            "message": "User created successfully",}),201
    except Exception as e:
        return jsonify({
            "message": "An error occurred while creating the user",
            "error": str(e)
        }), 500
        
    
    
@user_bp.route('/users', methods=['GET'])
def get_users():
    users = User.query.all()
    user_list = []
    for user in users:
        user_data = {
            "id": user.id,
            "name": user.name,
            "country": user.country,
            "contact": user.contact,
            "profile_image": user.profile_image
        }
        user_list.append(user_data)
    return jsonify(user_list), 200
