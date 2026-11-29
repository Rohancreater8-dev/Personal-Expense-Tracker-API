## Personal Expense Tracker API

A RESTful API built with Python and FastAPI to manage personal expenses.

## Features

- Create, read, update, and delete expenses (CRUD)
- Filter expenses by category and date
- Filter expenses by date range
- Calculate total expenses
- Generate category-wise expense summaries
- Generate monthly expense summaries
- Input validation and error handling

## Technologies Used

- Python
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- Uvicorn

## Installation

# Clone the repository:

git clone YOUR_GITHUB_REPOSITORY_URL
cd Personal-Expense-Tracker-API

# Create and activate a virtual environment:

python -m venv venv
source venv/bin/activate

# Install dependencies:

pip install -r requirements.txt

# Run the Application

uvicorn main:app --reload

# API Documentation

Once the server is running, open:

http://127.0.0.1:8000/docs
