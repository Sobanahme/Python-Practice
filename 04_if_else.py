age = int(input("Enter Your Age"))

if age >= 18:
    print("You are eligible to vote")
else:
    print("You are not eligible to vote")    

number = int(input("Enter Your Number"))
if number % 2 == 0:
    print("Even Nuumber")
else:
    print("Odd Number")    
    
marks = int(input("Enter Your Marks"))
if marks >= 80:
    print("A Grade")
elif marks >= 70:
    print("B Grade")
elif marks >= 50:
    print("D Grade")    
else:
    print("Fail")    


username = input("ENter You User NAme")
password = input("Enter Your Password")

if username.title() == "Soban":
    if(password == "123456"):
        print("Login Successfully")
    else:
        print("Worng Password")
else:
    print("Worng User NAme")

ElectricityUnit = int(input("ENter Your Units"))

if ElectricityUnit <= 100:
    bill = ElectricityUnit * 10
elif ElectricityUnit <= 200:
    bill = ElectricityUnit * 20    
else:
    bill = ElectricityUnit * 35

print(f"Your Electric City Monthly Bill is{bill}")    



# Final challenge – If Else
# Ab ek chhota sa challenge:
# ATM Withdrawal System
# User ke paas Rs. 10,000 balance hai.
# User withdrawal amount enter kare.
# Agar amount balance se zyada hai → Insufficient Balance
# Agar amount 0 ya negative hai → Invalid Amount
# Warna remaining balance show karo.
# Example

# Enter Withdrawal Amount: 3000
# Remaining Balance: 7000