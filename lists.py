# List in Python
week = ["saturday", "sunday", "monday", "tuesday", "wednesday", "thursday", "friday"]
print(len(week))

count = 0
print("Today is: ", week[count])

count = 3
print("Today is: ", week[count])

day1 = [2248, "52", ["mehr", "aban"], "tir", 3.5]
print(len(day1))

print(day1[2])
print(day1[3])
print(day1[3][1])
print(day1[2][1][2])
print(day1[-3][-1][-4])
print(day1[-3][1][-4])

m1 = [2492, "324", ["arak", "tehran"], "security",
      508, [53, "71"], ["PC", "HTC", [], ["iran"]]]

print(len(m1))
print(m1[6])
print(m1[6][3])
print(m1[6][3][0][0])

m2 = [100, 200, 300, 400, 500]

print(len(m2))

m2[0] = 50
print(m2)

m2[1:3] = [600, 700]
print(m2)

m2[2] = []
print(m2)

m2[1:3] = []
print(m2)

m2[0:1] = []
print(m2)

m2[1:1] = [200, 300]
print(m2)

["a", 3]*5
print(["a", 3]*5)

m1 = [50, 100, 150, 200, 250]
m1[:] = []
print(m1)

m1 = [50, 100, 150, 200, 250]
del(m1)
# print(m1)

# List Methods
List1 = ["tehran", "shiraz", "rasht"]
List1.append("bam")
print(List1)

List1.append(98)
print(List1)

List1.remove(98)
print(List1)

List1.remove("rasht")
print(List1)

print(List1.index("tehran"))
print(List1.index("bam"))

List1.append("arak")
List1.append("rasht")
List1.append("bam")

print(List1)
print(List1.count("bam"))

List1.extend(List1)
print(List1)

List1.extend(["yazd", "kerman"])
print(List1)

List1.insert(3, "karaj")
print(List1)

List2 = [2, 7, 9, 3, 4]
List2.sort()
print(List2)

List3 = ["x", "m", "a", "c", "d", "l"]
List3.sort()
print(List3)