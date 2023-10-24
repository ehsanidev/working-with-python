# condition exercize
daynum = int(input("Enter Your Number: "))

month = 0
day = 0

if 0 < daynum <=106 :
  month = (daynum // 31 + 1)
  day = daynum % 31
if 106 < daynum <= 365 :
  daynum -= 186
  month = (daynum // 30) + 1 + 6
  day = daynum % 30
else :
  print("The day number is out of range")
print("Today is: ",month, ".", day)