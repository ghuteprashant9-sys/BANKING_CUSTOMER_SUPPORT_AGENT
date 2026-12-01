from apps.tools.banking_tools import (
    get_customer_details,
    get_account_details,
    get_transaction_history
)

email = "rahul@test.com"

# Test 1: Customer details
print("\nCUSTOMER DETAILS:")
print(get_customer_details.invoke({"email": email}))

# Test 2: Account details
print("\nACCOUNT DETAILS:")
print(get_account_details.invoke({"email": email}))

# Test 3: Transaction history
print("\nTRANSACTION HISTORY:")
print(get_transaction_history.invoke({"email": email}))