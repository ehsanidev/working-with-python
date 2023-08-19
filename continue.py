a = 20
b = 30

# conditions
if not (a and b):
  print("OK!")
else:
  print("NO!")

if (a or b):
  print("OK!")
else:
  print("NO!")

# bitwise operators
var1 = 20
var2 = 12
count = 0
count = var1 & var2
print(count)

var1 = ~ var1
print(var1)

count = var2 << 3
print(count)

# nested operators
a= [1, 5, 12]
b= [(a), 22]
print(a not in b)
print(a in b)


s1 = 7
s2 = 3
print(s1 is 7)
print(s1 is s2)

print(s2 is not 7)

# strings

a = "Hack and Security"
print(a)

b = a[3]
print(b)

c = a[1:9]
print(c)

print(a[:4])
print(a[0:4])
print(a[4:])

anew = "c" + a[2:]
print(anew)

a3 = a + " fOR IRANIAN HACKERS"
print(a3)

a4 = a[:5] + "X" + a[6:]
print(a4)

length = len(a)
print(length)

last = a[length-1]
print(last)

last3 = a[length-4]
print(last3)