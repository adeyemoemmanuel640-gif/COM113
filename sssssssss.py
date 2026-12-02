admission=input("have you been offered admission? yes/no:")

if admission=="yes":
    school_fee=input("have you paid your school fees? yes/no:")
    
    if school_fee=="yes":
        print("admission successful,welcome to ACTECH")
    else:
        print("please consult the admin to pay your school fees")
else:
    print(" you have not been offered admission")
    
        