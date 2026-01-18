import re

def check_password_strength(password):
    strength = 0
    remarks = ""

    #1. Checks the length of the password
    if len(password) >= 9:
       strength += 1

    else:
        remarks += "-Password too short(min 9 characters)."

    #2. Checks for lowercase
    if re.search(r"[A-Z]", password):
        strength += 1
    
    else:
        remarks += "-Missing lowercase letter."

    #3. Checks for uppercase

    if re.search(r"[A-Z]", password):
        strength += 1

    else:
        remarks += "-Missing a uppercase."

    #4. Checks for digits
    if re.search(r"\d" , password):
     strength += 1

    else:
        remarks += "-Missing a number." 

    #5. Checks for special characters
    if re.search(r"[!@#$%^&*(),.?\":{}/<>]", password):
        strength +=1

    else:
        remarks += "-Missing a symbol."

        return strength, remarks

    #Example usage
    pwd = input("Enter password to test:")
    score, feedback = check_password_strength(pwd)
     
    print(f"Strength Score :{score}/5")
    if score < 5:
        print(f"suggestions:{feedback}")

    else:
        print("password status : Strong!")