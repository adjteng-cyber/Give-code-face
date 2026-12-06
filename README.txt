Adwoa Asamoabea Boateng 90323030 COHORT A

Trotro Fare Calculator
A program that works out the fare for a trotro trip in Ghana. It uses the
trip distance, the departure time and whether the passenger is a student.

How the fare is calculated

Base fare: GHS 5 per km
Peak charge: GHS 5 extra if you leave between 8 and 9, or between 13 and 15 
Student discount: GHS 5 off if you answer `Yes` or `yes`
If you answer anything other than `Yes`, `yes`, `No` or `no` to the student
question, the program prints nothing.

How to run the code

1. Open 'main.py' in Python. 
2. Answer the questions when asked:
   - your name
   - the distance in km (for example `7` or `2.5`)
   - your departure time as a whole number in 24-hour time (for example `13` for 1pm)
   - whether you are a student (`Yes` or `No`)

The program then prints your fare, for example: Thank you Otema, your trip of 7.0 km costs GHS 30.0

Link to live app
https://claude.ai/artifact/7sjWbqr3Dtd8SEkMWPQu4r

Test table

|   | Name | Distance (km) | Departure time | Student? | Expected fare        | Receipt                                             |
| 1 | Kofi |     7         | 7              | Yes      | 35 + 0 − 5 = 30.0    | Thank you Kofi, your trip of 7.0 km costs GHS 30.0  |
| 2 | Ama  |     7         | 8              | Yes      | 35 + 5 − 5 = 35.0    | Thank you Ama, your trip of 7.0 km costs GHS 35.0   |
| 3 | Yaw  |     10        | 14             | No       | 50 + 5 = 55.0        | Thank you Yaw, your trip of 10.0 km costs GHS 55.0  |
| 4 | Esi  |    2.5        | 20             | no       | 12.5 + 0 = 12.5      | Thank you Esi, your trip of 2.5 km costs GHS 12.5   |
| 5 | Kwame|	 4         | 15             | yes      | 20 + 5 − 5 = 20.0    | Thank you Kwame, your trip of 4.0 km costs GHS 20.0 |

Part 3 reflection
1. I still see my clarifying rules like the 24-hour clock, title, and question structure. Only the receipt changed, using font colours in a text box instead of one sentence.
2. At first, I wrote student == 'yes ' which Python reads as true, so even students typing 'no' got the discount. I caught it when my test calculations turned out wrong.
3. It added a calculate fare button, background colour, ticket design, and font styles. Designed visuals make navigation easier than raw code.
4. Trotro passengers and students can use this app to calculate route-based fares and discounts. 
 
CLAUDE PROMPT

FIRST PROMPT 
Here is my Python program. Build a simple, mobile-friendly web page that does exactly the same thing. Keep every rule, number and condition from my code the same. Don't add new features:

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

SECOND PROMPT 
Here is my Python program. Build a simple, mobile-friendly web page that does exactly the same thing. Keep every rule, number and condition from my code the same. Don't add new features:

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
    print("Thank you", name ,"," "your trip of", distance, "km costs GHS", total + peak - student_discount)
elif student == "No" or student == "no":
    print("Thank you", name,"," "your trip of", distance, "km costs GHS", total + peak)

THIRD PROMPT
Add a trotro icon to the page 
