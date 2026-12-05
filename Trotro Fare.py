# Trotro fare calculator

#Peak times
morning_peak, morning_end = 8,9
afternoon_peak, afternoon_end = 13,15


# This section asks the user for data
name =(input("Welcome, enter your name: "))
distance = float(input("Enter distance in km: "))
time = int(input("Enter your time of departure assuming 13 is 1pm: "))


# This section is data used to calculate the total fare price 
price_per_km = 5
student_discount = 5
peak_time = 5
total = price_per_km * distance 


student =(input("Are you a student? Yes or No "))


if student == "Yes" or "yes":
    print("Thank you, your trip of", distance, "km costs GHS", total + peak_time - student_discount)
elif student == "No" or "no":
    print("Thank you, your trip of", distance, "km costs GHS", total + peak_time)
    

