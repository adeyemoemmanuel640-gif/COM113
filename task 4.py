vault_balance = 500000
approved_count = 0
rejected_count = 0
total_disbursed = 0
total_applications = 0

while True:

    applicant_name = input("Enter applicant name (or exit): ")

    if applicant_name == "exit":
        break

    age = int(input("Enter age: "))
    monthly_income = int(input("Enter monthly income: "))
    loan_amount = int(input("Enter loan amount: "))
    credit_history = input("Enter credit history (GOOD/BAD): ")

    total_applications = total_applications + 1

    if age >= 18 and monthly_income >= 50000 and credit_history != "BAD" and loan_amount <= vault_balance:

        print("Loan Approved")

        vault_balance = vault_balance - loan_amount
        total_disbursed = total_disbursed + loan_amount
        approved_count = approved_count + 1

    else:

        print("Loan Rejected")
        rejected_count = rejected_count + 1

print("Total Applications:", total_applications)
print("Approved Applications:", approved_count)
print("Rejected Applications:", rejected_count)
print("Total Money Disbursed:", total_disbursed)
print("Remaining Vault Balance:", vault_balance)