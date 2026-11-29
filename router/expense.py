from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session
from database import get_db
import crud
from schemas import ExpenseCreate,ExpenseResponse,ExpenseUpdate
from datetime import date


router = APIRouter()

@router.post("/expenses",response_model=ExpenseResponse)
def create_expense(expense:ExpenseCreate,db:Session=Depends(get_db)):
    return crud.create_expense_crud(db,expense)

@router.get("/expenses",response_model=list[ExpenseResponse])
def get_all_expenses(category:str=None,date:date=None,start_date:date=None,end_date:date=None,db:Session=Depends(get_db)):
    return crud.get_all_expenses_crud(db,category,date,start_date,end_date)

@router.get("/expenses/{expense_id}",response_model=ExpenseResponse)
def get_expense(expense_id:int,db:Session=Depends(get_db)):
    expense = crud.get_expense_crud(expense_id,db)

    if expense is None:
        raise HTTPException(
            status_code = 404,
            detail = "Expense not found"
        )

    return expense

@router.put("/expenses/{expense_id}",response_model=ExpenseResponse)
def update_expense(expense_id:int,expense:ExpenseUpdate,db:Session=Depends(get_db)):
    expenses = crud.update_expense_crud(expense,expense_id,db)

    if expenses is None:
        raise HTTPException(
            status_code = 404,
            detail = "Expense not found"
        )

    return expenses

@router.delete("/expenses/{expense_id}")
def delete_expense(expense_id:int,db:Session=Depends(get_db)):
    expense = crud.delete_expense_crud(expense_id,db)

    if expense is None:
        raise HTTPException(
            status_code = 404,
            detail = "Expense not found"
        )

    return expense

@router.get("/expenses/summary/total")
def get_total_expense(db:Session=Depends(get_db)):
    return crud.get_total_expenses_crud(db)


@router.get("/expenses/summary/category")
def get_category_summary(db:Session=Depends(get_db)):
    return crud.get_category_summary_crud(db)


@router.get("/expenses/summary/monthly")
def get_monthly_summary(db:Session=Depends(get_db)):
    return crud.get_monthly_summary_crud(db)
