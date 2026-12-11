
import calendar

# Taking input from the user 
print("~"*70)
print("-"*70)
print("Welcome to our Digital Calender Generator")
print("-"*70)
print("...Time is yours use it at your own but Program is Our ...")
print("-"*70)
year = int(input("Enter Year: "))
month = int(input("Enter Month (1-12): "))
print("-"*70)

# Generating the calendar
cal = calendar.month(year, month)

# Displaying the calendar
print("\n", cal)

# Saving the calendar in a text file
filename = f"Calendar_{year}_{month}.txt"

with open(filename, "w") as file:
    file.write(cal)
print("-"*70)
print(f"Calendar successfully saved in {filename}")
print("-"*70)
print("~"*70)
input("Press enter to Exit")
