import calendar
year =int(input("Enter year: "))
for x in range(1,13):
    month = x
    cal = calendar.month(year, month)
    print(cal)