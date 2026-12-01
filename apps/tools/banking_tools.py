from apps.database.db import SessionLocal
from apps.database.models import Customer , Account , Transaction
from langchain.tools import tool


# ## Customer details

@tool
def get_customer_details(email:str):
    """Retrieve mock customer details using their email."""

    db = SessionLocal()

    try:
        customer = db.query(Customer).filter_by(
            email=email
        ).first()


        if not customer:
            return"Customer not found"


        return{
            "customer_id":customer.id,
            "name": customer.name,
            "email": customer.email,
            "phone": customer.phone
        }

    finally:
        db.close()


# ## Account details

@tool
def get_account_details(email: str):
    """Retrieve mock account details using their email."""

    db = SessionLocal()

    try:
        customer = db.query(Customer).filter_by(
            email=email
        ).first()


        if not customer:
            return"Customer not found."


        account = db.query(Account).filter_by(
            customer_id=customer.id
        ).first()


        if not account:
            return "No account found"


        return{
            "account_number": account.account_number,
            "account_type": account.account_type,
            "balance": account.balance
        }

    finally:
        db.close()


# ## Transcation history

@tool
def get_transaction_history(email: str):
    """Retrieve mock transcation details using their email."""

    db = SessionLocal()

    try:
        customer = db.query(Customer).filter_by(
            email=email
        ).first()

        if not customer:
            return"Customer not found."

        account = db.query(Account).filter_by(
             customer_id=customer.id
         ).first()

        if not account:
            return"No account found."
        
        transactions = db.query(Transaction).filter_by(
            account_id=account.id
        ).order_by(
            Transaction.transaction_date.desc()
        ).all()

        if not transactions:
            return "No transactions found."

        return [
            {
                "type": transaction.transaction_type,
                "amount": transaction.amount,
                "description": transaction.description,
                "date": str(transaction.transaction_date)
            }
            for transaction in transactions
        ]

    finally:
        db.close()



        
        


    

        

            
        


            



   

