# Trotro fare calculator

#Peak times
morning_peak, morning_end = 8,9
afternoon_peak, afternoon_end = 13,15


# This section asks the user for data
name =(input("Welcome, enter your name: "))
distance = float(input("Enter distance in km: "))
time = int(input("Enter your time of departure Assuming 13 is 1pm: "))


# This section is data used to calculate the total fare price 
price_per_km = 5
student_discount = 5
peak_time = 5
total = price_per_km * distance 


student =(input("Are you a student? Yes or No "))

if morning_peak <= time <= morning_end or afternoon_peak <= time <= afternoon_end:
    peak = peak_time
else:
    peak = 0
    
if student == "Yes" or student == "yes":
    print("Thank you", name,"," "your trip of", distance, "km costs GHS", total + peak - student_discount)
elif student == "No" or student == "no":
    print("Thank you", name,"," "your trip of", distance, "km costs GHS", total + peak)
