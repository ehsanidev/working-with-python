# if condition

num = -25

if num < 0 :
  print("The Number is negative")
if num == 0 :
  print("good")
print("oOps!")

num = int(input("Enter your number: "))
if num%2 ==0 :
  print("Number is Even")
if num%2 !=0 :
  print("Number is Odd")
print("the end!")

num = int(input("Enter your number: "))
if num%2 ==0 :
  if num%3 ==0 :
    print(num)
print("bye bye!")

# else condition
if num>=0 :
  print(num)
else :
  print("sorry")

num = int(input("Enter your number: "))
if num <=100 :
  if num %2 == 0 :
    if num %3 ==0 :
      print(num)
    else :
      print(num*3)
  else :
    print(num*2)
if 100<num<200 :
  if num %5 ==0 :
    print(num)
else :
  print("The number is out of range")
print("good")

# elif condition
if 100<num<200 :
  if num %5 ==0 :
    print(num)
elif 10<num<100 :
  print(num)