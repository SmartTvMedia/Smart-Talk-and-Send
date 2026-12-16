from app.extension import db
import uuid

class Contact(db.Model):
    __tablename__ = "contacts"
    
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4())) 
    name = db.Column(db.String(100), nullable=False)
    contact = db.Column(db.String(20), unique=True, nullable=False)
    