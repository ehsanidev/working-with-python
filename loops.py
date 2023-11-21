# while loop
num = 15
while num > 0 :
  print(num)
  num = num - 1

a = 7
while a%2 == 0 :
  print(a/2)
  a = a + 1
while a%2 != 0 :
  print(a*2)
  a = a + 1

b = 12
while b<=10 :
  while b<=10 :
    print(b*5)
    b = b + 1
  else :
    print(b - 1)
    b = b + 1
else:
  print("The number is out of range")
  b = b + 1
print("bye")


# for in loop
a = "ehsanidev"
for ch in a : #ch => character
  print(ch)


a1 = "behrouz"
a2 = "mansoori"
a3 = a1 + a2
for ch in a1 :
  print(ch)

day = ["saturday", "sunday", "monday", 
       "tuesday", "wednesday", "thursday", 
       "friday"]

for a in day :
  print("Today is: ", a)
print("good")

a = ("a", "b", "c", "d")
for index in range(len(a)) :
  print("result: ", a[index])
print("good")

a = ("a", "b", "c", "d")
for index in range(len(a)-1) :
  print("result: ", a[index])
print("good")
