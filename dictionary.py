dic = {}

dic = {1:"one", 2:"two", 3:"three"}
print(dic)

t1 = (20, 15, 18, 10)
math, physics, arabic, english = t1

nomre = {"math":20, "physics":15, "arabic":18, "english":10}

nomre2 = {56:12, 23:"B", "arabic":10}

print(nomre["math"])
# print(nomre[18]) #error result
print(nomre["arabic"])

# print(nomre[1:3]) #error result

dic3 = {}
dic3["first"] = "one"
print(dic3)

dic3["second"] = "two"
print(dic3)

dic4 = {(1,2):"m1", (3,6):56, "s":16, 22:33}
print(dic4)

print(dic4[(1,2)])
print(dic4[(3,6)])

dic5 = {(2,3):"b1", "m":15, "m":28}
print(dic5["m"])

dic7 = {(1,2):"a", (3,6):95}
dic7[(1,2)] = "b"
print(dic7)

d1 = {1:"h", 3:"sh", 7:"nd"}
d2 = {2:"b1", 4:"ss", 8:9, "x":"v"}
# d1 = d1 + d2 #error
# d1 = d1 * 2 #error
# print(d1)
del d1
# print(d1)

print(len(d2))

print(2 in d2)
# print("b1" in d2) #error

print("b1" not in d2)
print("x" in d2)

# methods for dictionary
dic = {"first":"one", "second":"two", "third":"three", "fourth":"four"}

dic.clear()
print(dic)

# dic.has_key("first") #error
# print(dic)
dic = {"first":"one", "second":"two", "third":"three", "fourth":"four"}
dic.keys()
print(dic.keys())

print(dic.values())

print(dic.items())

print(dic.get(("five"), 0))

dic8 = dic.copy()
print(dic8)
