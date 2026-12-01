from apps.database.db import SessionLocal
from apps.database.models import Customer, Account, Transaction


def insert_sample_data():
    db = SessionLocal()

    try:
        existing_customer = db.query(Customer).filter_by(
            email="rahul@test.com"
        ).first()

        if existing_customer:
            print("Sample customer already exists!")
            return

        customer = Customer(
            name="Rahul Sharma",
            email="rahul@test.com",
            phone="123456789"
        )

        db.add(customer)
        db.flush()

        account = Account(
            account_number="Bank101",
            account_type="savings",
            balance="24450.00",
            customer_id=customer.id
        )

        db.add(account)
        db.flush()

        transaction1 = Transaction(
            transaction_type="Deposit",
            amount=10000,
            description="Cash deposit",
            account_id=account.id
        )
        transaction2 = Transaction(
            transaction_type="Deposit",
            amount=10000,
            description="Cash deposit",
            account_id=account.id)


        db.add_all([transaction1,transaction2])
        db.commit()

        print("Sample banking data inserted successfully!")

    except Exception as e:
        db.rollback()
        print("Error inserting sample data :", e)
    finally:
        db.close()


if __name__ == "__main__":
    insert_sample_data()