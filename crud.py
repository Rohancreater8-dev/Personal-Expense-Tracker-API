from sqlalchemy.orm import Session
from schemas import ExpenseCreate,ExpenseUpdate
from models import Expense
from sqlalchemy import func

def create_expense_crud(db:Session,expense:ExpenseCreate):
    new_expense = Expense(
        title = expense.title,
        amount = expense.amount,
        category = expense.category,
        description = expense.description,
        date = expense.date
    )

    db.add(new_expense)
    db.commit()
    db.refresh(new_expense)
    return new_expense

def get_all_expenses_crud(db:Session,category=None,date=None,start_date=None,end_date=None):
    query = db.query(Expense)

    if category:
        query = query.filter(Expense.category == category)

    if date:
        query = query.filter(Expense.date == date)

    if start_date:
        query = query.filter(Expense.date >= start_date)

    if end_date:
        query = query.filter(Expense.date <= end_date)

    return query.all()

def get_expense_crud(expense_id:int,db:Session):
    new_expense = (
        db.query(Expense)
        .filter(Expense.id == expense_id)
        .first()
    )

    return new_expense

def update_expense_crud(expense:ExpenseUpdate,expense_id,db:Session):
    new_expense = (
        db.query(Expense)
        .filter(Expense.id == expense_id)
        .first()
    )

    if new_expense:
        new_expense.title=expense.title
        new_expense.amount=expense.amount
        new_expense.category=expense.category
        new_expense.description=expense.description
        new_expense.date=expense.date

        db.commit()
        db.refresh(new_expense)
    return new_expense

def delete_expense_crud(expense_id:int,db:Session):
    new_expense = (
        db.query(Expense)
        .filter(Expense.id == expense_id)
        .first()
    )

    if new_expense:
        db.delete(new_expense)
        db.commit()
    return new_expense

def get_total_expenses_crud(db:Session):
    total =  db.query(func.sum(Expense.amount)).scalar()
    return total

def get_category_summary_crud(db:Session):
    result = db.query(
        Expense.category,
        func.sum(Expense.amount)
    ).group_by(Expense.category).all()

    return[
        {
            "category":row[0],
            "total":row[1]
        }
    for row in result
]

def get_monthly_summary_crud(db:Session):
    result = db.query(
        func.strftime("%Y-%m",Expense.date),
        func.sum(Expense.amount)
    ).group_by(func.strftime("%Y-%m",Expense.date)).all()

    return[
        {
            "month":row[0],
            "total":row[1]
        }
    for row in result
]


