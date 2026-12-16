# Talk&Send

A voice-controlled messaging application built with a modular Python/Flask backend and SQLAlchemy ORM.

## Architecture & Current Progress
- **Database Layer (`app/models/`)**: `User`, `Contact`, and `Message` models managed with Flask-Migrate (Alembic).
- **Modular API Routes (`app/routes/`)**: Blueprint-based REST endpoints for user management, contact lookup, messaging, and voice command parsing.
- **Voice Processing Pipeline**: Two-stage workflow capturing spoken input and parsing natural language commands (recipient contact + message body) for delivery.

## Setup & Run
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
flask db upgrade
python run.py