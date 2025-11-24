# Late Show API

This project is a Flask-based backend API for managing a Late Night TV show domain, including episodes, guests, and appearances. It demonstrates Flask application setup, database modeling with SQLAlchemy, RESTful API development, data validation, migrations, and testing.

## Setup Instructions

1. Create and activate a virtual environment:
   ```bash
   python3 -m venv env
   source env/bin/activate  # macOS/Linux
   # or 
   env\Scripts\activate     # Windows
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the Flask app:
   ```bash
   cd server
   python app.py
   ```
   
4. Visit [http://localhost:5555](http://localhost:5555) to verify the server is running.

## Project Structure

```
your-repo/
├── server/
│   ├── app.py                # Main application file (Controller)
│   ├── models.py             # Database models (Model)
│   ├── seed.py               # Database seeding script
│   └── testing/
│       ├── conftest.py       # Pytest configuration
│       ├── models_test.py    # Model tests
│       └── app_test.py       # API endpoint tests
├── env/                       # Virtual environment (not in git)
├── migrations/                # Flask-Migrate files (not in git)
├── .gitignore
├── requirements.txt
└── README.md
