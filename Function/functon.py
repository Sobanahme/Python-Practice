def Intro():
 print("Hi,My Name is Soban.I am Software Devloper.")

Intro()
Intro()
Intro()

def student(name):
    print("WellCome",name)
student("Soban")    

def calculation_bill(price,quantity):
    total = price*quantity
    print("Total Bill",total)
calculation_bill(10,150)    
calculation_bill(20,650)

def employersalary(salary,bouns,tax):
    gross = salary + bouns
    net = (gross * tax / 100)
    print(net)

employersalary(25000,5000,10)    
employersalary(28000,3000,10)    

# ------------//

def welcome():
 print("Welcome to Python Programming")


welcome()
welcome()
welcome()

num = 100
def temp_f_to_c():
    calc = (num - 32) * 5/9
    print(calc)    

temp_f_to_c()    


def temp_f_to_c(num):
    calc = (num-32)*5/9
    print(calc)


temp_f_to_c(100)
temp_f_to_c(102)
temp_f_to_c(212)


def area(length,width):
    print( "Area Is",length*width)

area(100,50)   
area(100,100)   
area(100,250)   


def calculate_total(price,quantity):
    calctotal = price*quantity
    return calctotal

storevariable = calculate_total(1200,50)    

print("This is Return Methode",storevariable)



def student_info(name,course="Python"):
    return name +' '+ course

info = student_info("Soban")
print(info)


def salary_calculator(salary,bouns,tax):
    gross = salary + bouns
    tax = (gross*tax/100)
    net = tax - gross
    return net

nettotal = salary_calculator(20000,2000,3000)   
print("This is Net Total",nettotal)


def check_number(num):
    if num > 0:
        return "Positive"
    elif num < 0:
        return "Negative"
    else :
        return "Zero"  

chkno1 = check_number(6)
chkno2 = check_number(0)
chkno3 = check_number(-1)
print(chkno1)
print(chkno2)
print(chkno3)

def even_odd(num):
    remainder =  num % 2
    if(remainder == 0):
        return "Even Number"
    elif(remainder == 1):
         return "Odd Number"   
    
storeevenodd1 = even_odd(10)
storeevenodd2 = even_odd(15)
storeevenodd3 = even_odd(18)
storeevenodd4 = even_odd(22)

print(storeevenodd1)
print(storeevenodd2)
print(storeevenodd3)
print(storeevenodd4)

def Maxnumber(num1,num2,num3):
    if (num1>num2 and num1 > num3):
        return "Max num1 is",num1
    elif(num2 > num1 and num2 > num3):
        return "Max num2 is",num2
    else:
        return "Max num3 is",num3

num1 = Maxnumber(10,20,30)        
num2 = Maxnumber(30,20,10)        
num3 = Maxnumber(5,50,20)  

print(num1)
print(num2)
print(num3)

def vowel_check(vowel):
    if vowel.lower() in ["a","e","i","o","u"]:
        return "Is Vowel"
    else:
        return "Consonanat"

vowl = vowel_check("a")
vowl1 = vowel_check("B")
vowl2 = vowel_check("c")
vowl3 = vowel_check("z")
vowl4 = vowel_check("U")

print(vowl)
print(vowl1)
print(vowl2)
print(vowl3)
print(vowl4)


def student_detail(name,age,corse):
    return name,age,corse

studentinfo = student_detail(age='22',corse='Agentic AI',name="Soban")    

print(studentinfo)


def student_detail(name,salary,corse = "Python"):
    return name,salary,corse

studentinfo1 = student_detail(salary ='2200',name="Soban")    
studentinfo2 = student_detail(corse="Agentic AI", name="Soban",salary ='25000')    

print(studentinfo1)
print(studentinfo2)

def fullname(firstname,lastname):
     fullname =   str(firstname) + ' ' + str(lastname)
     return fullname

fullnameoutput1 = fullname("Soban","Ahmed")
fullnameoutput2 = fullname("Soban",1326)
fullnameoutput3 = fullname(5557,1326)

print(fullnameoutput1)
print(fullnameoutput2)
print(fullnameoutput3)


def calculatesum(*args):
    total = 0
    for sumargs in args:
        total = total + sumargs
    return total        

total1 = calculatesum(10,50,110,20)
total2 = calculatesum(10,20,20)
total3 = calculatesum(10,20,-20)

print(total1)
print(total2)
print(total3)

def findmax(num1,*args):
    maxnum = 0
    if num1 > maxnum:
        maxnum = num1

    for find in args:
        find1 = find
        if find1 > maxnum:
            maxnum = find1
        
    return "Max Number is",maxnum

maxnum = findmax(150,10,20,30,200)        
maxnum1 = findmax(500,10,20,30,200)   
maxnum2 = findmax(20,10,20,30,80)   
print(maxnum)
print(maxnum1)
print(maxnum2)


def findmin(*args):
    minmunvar = args[0]
    for minimum in args:
        minimumnumber = minimum

        if minimumnumber < minmunvar:
            minmunvar = minimumnumber    
    return   "Minimum Number is", minmunvar

minnumber1 = findmin(10,5,4,3,100)
minnumber2 = findmin(100,50,25,75,20)
minnumber3 = findmin(50,25,75,100)

print(minnumber1)
print(minnumber2)
print(minnumber3)


def evensum(*args):

    total = 0
    for even in args:
        num = even
        if num % 2 == 0:
            total = total + num
    return total            

evensum1 = evensum(10,15,25,22,18)    
evensum2 = evensum(0,20,50,14,13,17)

print(evensum1)
print(evensum2)

def evensum(*args):

    total = 0
    for even in args:
        num = even
        if num % 2 == 1:
            total = total + num
    return total            

evensum1 = evensum(10,15,25,22,18)    
evensum2 = evensum(0,20,50,14,13,17)

print(evensum1)
print(evensum2)


def countnum(*args):

    positive = 0
    negative = 0
    zero = 0

    for count in args:     

        if count > 0:
            positive += 1
        
        elif count < 0:
         negative += 1
        
        else:
             zero += 1      
    return positive,negative,zero

positivecount = countnum(10,-10,0,-60,50,35)
negativecount = countnum(-10,-50,-40,10,0,50)
zerocount = countnum(0,1,0,-1,0)

print(positivecount)
print(negativecount)
print(zerocount)


