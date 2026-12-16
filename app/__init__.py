from flask import Flask
from app.extension import db,migrate,mail
from flask_cors import CORS
from app.routes.user import user_bp
from app.routes.contact import contact_bp
from app.routes.message import message_bp


def create_app():
    
    app=Flask(__name__)
    
    app.config['SQLALCHEMY_DATABASE_URI']='sqlite:///database.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    
    db.init_app(app)
    migrate.init_app(app,db)
    mail.init_app(app)
    CORS(app)
    
    app.register_blueprint(message_bp)
    app.register_blueprint(user_bp)
    app.register_blueprint(contact_bp)
    return(app)
    
    
 
