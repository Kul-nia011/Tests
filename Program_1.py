# WAP in Python to check if a year entered by the user is a leap year or not.
year=int(input("Enter an year (in numbers): "))

#leap year is every 4 years
if year%4==0 and year!=100 :
    print(f"{year} was a leap year")
elif year%400==0:
    print(f"{year} was a leap year")
else:
    print(f"{year} was not a leap year")

