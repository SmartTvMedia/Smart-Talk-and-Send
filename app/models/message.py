from app.extension import db
import uuid


class Message (db.Model):
    __tablename__ = "messages"
    id= db.Column(db.String(36), primary_key=True, default=lambda:str(uuid.uuid4()))
    sender_id = db.Column(db.String(36),nullable=True)
    recipient_id = db.Column(db.String(36), db.ForeignKey('contacts.id'))
    content = db.Column(db.String(36),nullable=True)
    time_stamp = db.Column(db.String(36),nullable=True)
    status=db.Column(db.String(36),nullable=False)