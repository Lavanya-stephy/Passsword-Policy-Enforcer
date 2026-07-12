from adv_PPE_8 import PasswordChecker

print("-"*130)
print("Welcome to PASSWORD POLICY ENFORCER!!")
print("-"*130)

checker=PasswordChecker()

while True:
    password=input("Enter password: ")
    username=input("Enter username(optional): ")
    print()
    if username:
        valid,error=checker.check(password,username)
    else:
        valid,error=checker.check(password)

    if valid:
        print("YOUR PASSWORD IS VALID✅")
        
    else:
        for err in error:
            print(err)

    pst=checker.p_stren(password)
    if pst>0.5:
        print(f"Your Password strength is {pst} (STRONG)")
    else:
        print(f"Your Password strength is {pst} (WEAK)")
    print()
    print("-"*80)
    gen=input("Want me to generate password?(yes/no): ")
    print()
    if gen.lower()=="yes":
        g_pass=checker.generate(12)
        print(f"The Generated password: {g_pass}")
    print()
    print("-"*80)
    val=input("Want to check another password?(yes/no): ")
    if val.lower()=="no":
        print("THANK YOU \nHAVE A NICE DAY!")
        break
        
    

