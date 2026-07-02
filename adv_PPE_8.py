
import re
from password_strength import PasswordStats

class PasswordChecker:
    def __init__(self):
        self.min_length = 8
        self.require_uppercase = True  
        self.require_lowercase=True
        self.require_digit=True
        self.require_character=True
        self.badword=["password","admin","12345","qwerty","letmein","welcome"]
    
    def check(self, password,username=None):
        errors = []
        
        if len(password) < self.min_length:
            errors.append("❌ Password too short (need 8+ characters)")
        
        if self.require_uppercase:
            found_upper = re.search(r'[A-Z]', password) 
            if not found_upper:  
                errors.append("❌ Password must have uppercase letter (A-Z)")

        if self.require_lowercase:
            found_lower=re.search('[a-z]',password)
            if not found_lower:
                errors.append("❌ Password must have lowercase letter (a-z)")

        if self.require_digit:
            found_digit=re.search('[0-9]',password)
            if not found_digit:
                errors.append("❌ Password must have digit (0-9)")

        if self.require_character:
            found_char=re.search(r'[^A-Za-z0-9]',password)
            if not found_char:
                errors.append("❌ Password must have special character (@#$....)")

        if self.contains_bad(password):
            errors.append("❌ Password contains a bad word (password, admin, etc.)")

        if username and username.lower() in password.lower():
            errors.append("❌ Password cannot contain your username")
            
        # Return result
        if len(errors) == 0:
            return True, ["✅ VALID!"]
        else:
            return False, errors

    def contains_bad(self,password):
        lower_pass=password.lower()
        for word in self.badword:
            if word in lower_pass:
                return True
        return False

    def p_stren(self,password):
        stat=PasswordStats(password)
        print(stat)
        stren=stat.strength()
        return stren

    def generate(self,length):
        import random
        upper="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        lower="abcdefghijklmnopqrstuvwxyz"
        num="1234567890"
        special="!@#$%^&*()-_=+[]{}.?<>"
        password=[random.choice(upper),random.choice(lower),random.choice(num),random.choice(special)]

        for i in range(length-4):
            all=upper+lower+num+special
            password.append(random.choice(all))

        return "".join(password)

if __name__=="__main__":
    checker = PasswordChecker()
    password1 = input("Enter password:  ")
    is_valid, errors1 = checker.check(password1)
    print(f"Password: {password1}")
    print(f"Valid: {is_valid}")
    for error in errors1:
        print(f"  {error}")

    print(f"Generated password: {checker.generate(8)}")

    print(f"Password strength(0-1): {checker.p_stren(password1)}")

