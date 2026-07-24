print("=======================================")
print("Checking if user is eligible for voting")
print("=======================================")

print()
print()

age_for_voting = int(input("Enter Your Age : "))

print()

print("Your age is : ", age_for_voting)

if(age_for_voting >= 18):
    print("Your are eligible for voting")
else : 
    print("Your age not eligible for voting")

print()
print("End of program of checking if user is eligible for voting")
print("----------=========--------------------------------------------")

print()
print()

print("================================")
print("Checking if user is pass or fail")
print("================================")

print()
print()

marks = int(input("Enter Your Marks : "))

print()

print("Your marks are : ", marks)

if(marks >= 35):
    print("You have passed")
    
else : 
    print("You have failed")

print()
print("End of program of checking if user is pass or fail")
print("------------------------------------------------------------")

print()
print()

print("=========================================")
print("Checking if a given number is odd or even")
print("=========================================")

print()
print()

number = int(input("Enter the number : "))

print()

print("The number is :  ", number)

if(number % 2 == 0) : 
    print(number , " is an even number")
    
else : 
    print(number , " is an odd number")
    
print()

print("End of checking if a given number is odd or even")
print("-----------------------------------------------------")

print()
print()

print("==================================================")
print("Checking if a given number is positive or negative")
print("==================================================")

print()
print()

number_1 = int(input("Enter the number : "))

print()

print("The number is :  ", number_1)

if(number_1 > 0) : 
    print(number_1 , " is a positive number")
    
else : 
    print(number_1 , " is a negative number")
    
print()

print("End of checking if a given number is positive or negative")
print("--------------------------------------------------------------")

print()
print()

print("==================================")
print("Checking if user is adult or minor")
print("==================================")

print()
print()

age = int(input("Enter the age : "))

print()

print("Your age is :  ", age)

if(age >= 18) : 
    print("User is adult")
    
else : 
    print("User is minor")
    
print()

print("End of checking if user is adult or minor")
print("------------------------------------------------")

print()
print()

print("=================================")
print("Checking if salary is above 50000")
print("=================================")

print()
print()

salary = int(input("Enter Your Salary : Rs."))

print()

print("Your salary is : Rs.", salary , ".00")

if(salary > 50000):
    print("Your salary is above Rs.50000.00")
    
else : 
    print("Your salary is below Rs.50000.00")

print()

print("End of program of checking if salary is above Rs.50000.00")
print("--------------------------------------------------------------")

print()
print()

print("===========================================")
print("Checking if mobile battery is normal or low")
print("===========================================")

print()
print()

battery = int(input("Enter Your Mobile Battery : "))

print()

print("Mobile Battery Remaining : ", battery, "%")

if(battery < 20):
    print("Mobile Battery is low")
    
else : 
    print("Mobile Battery is normal")

print()
print("End of program of checking if mobile battery is normal or low")
print("-----------------------------------------------------------------")

print()
print()

print("=============================================")
print("Checking if petrol is enough or refill needed")
print("=============================================")

print()
print()

petrol_litres = int(input("Enter Amount of Petrol (Ltr) : "))

print()

print("Amount of Petrol (Ltr) : ", petrol_litres , "ltr")

if(petrol_litres < 5):
    print("Refill needed")
    
else : 
    print("Petrol is enough")

print()
print("End of program of checking if petrol is enough or refill needed")
print("--------------------------------------------------------------------")

print()
print()

print("==========================================")
print("Checking if internet speed is fast or slow")
print("==========================================")

print()
print()

internet_speed = int(input("Enter Your Internet Speed : "))

print()

print("Your Internet Speed is : ", internet_speed , " Mbps")

if(internet_speed > 100):
    print("Your internet speed is fast")
    
else : 
    print("Your internet speed is low")

print()
print("End of program of checking if internet speed is fast or slow")
print("----------------------------------------------------------------------")

print()
print()

print("========================================")
print("Checking if temperature is hot or normal")
print("========================================")

print()
print()

temperature = int(input("Enter Temperature : "))

print()

print("Temperature is : ", temperature , "°C")

if(temperature > 40):
    print("Temperature is hot")
    
else : 
    print("Temperature is normal")

print()
print("End of program of checking if temperature is hot or normal")
print("--------------------------------------------------------------")

print()
print()

print("=============================================")
print("Checking if bank balance is sufficient or low")
print("=============================================")

print()
print()

bank_balance = int(input("Enter Your Bank Balance : "))

print()

print("Your Bank Balance is : Rs.", bank_balance , ".00")

if(bank_balance > 1000):
    print("Your Bank Balance is sufficient")
    
else : 
    print("Your bank balance is low")

print()
print("End of program of checking if bank balance is sufficient or low")
print("--------------------------------------------------------------------")

print()
print()

print("===================================================")
print("Checking if student's attendance is eligible or not")
print("===================================================")

print()
print()

percentage = int(input("Enter Your Percentage : "))

print()

print("Your Percentage : ", percentage, "%")

if(percentage > 75):
    print("Student's attendance is eligible")
    
else : 
    print("Student's attendance is not eligible")

print()
print("End of program of checking if student's attendance is eligible or not")
print("----------------------------------------------------------------------------")

print()
print()

print("=======================================================")
print("Checking if user is eligible for driving license or not")
print("=======================================================")

print()
print()

age_for_driving_license = int(input("Enter Your Age : "))

print()

print("Age : ", age_for_driving_license)

if(age_for_driving_license < 18):
    print("User is eligible for driving license")

else : 
    print("User is not eligible for driving license")

print()
print("End of program of checking if user is eligible for driving license or not")
print("-------------=======================--------------------------------------------")

print()
print()

print("=======================================")
print("Checking if CIBIL Score is good or poor")
print("=======================================")

print()
print()

CIBIL_score = int(input("Enter Your CIBIL Score : "))

print()

print("Your CIBIL Score is  : ", CIBIL_score)

if(CIBIL_score > 600):
    print("Your CIBIL Score is good")
    
else : 
    print("Your CIBIL Score is low")

print()
print("End of program of checking if CIBIL Score is good or poor")
print("---------------------------------------------------------------")

print()
print()

print("============================================")
print("Checking if PC is a Gaming PC or a Normal PC")
print("============================================")

print()
print()

ram = int(input("Enter RAM (GB): "))
storage = int(input("Enter Storage of PC : "))
gpu = input("Dedicated Graphics Card (True/False): ")

print()

print("RAM (GB) : " , ram , "GB")
print("Storage of PC : " , storage)
print("Dedicated Graphics Card : " , gpu)

if ram >= 16 and storage >= 512 and gpu == "True":
    print("Gaming PC")

else:
    print("Normal PC")

print()

print("End of program of checking if PC is Gaming PC or Normal PC")
print("----------------------------------------------------------------")