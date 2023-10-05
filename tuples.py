tuple = ("d", "ab4", 54, "25!")
tuple1 = "f", "b", 12, "cd"

print(type(tuple))
print(type(tuple1))

print(tuple[2])
print(tuple[:])
print(tuple[1:3])
print(tuple[-1:-3])

tuple2 = (30)
print(type(tuple2))

tuple2 = (30,)
print(type(tuple2))

tuple3 = "b"
print(type(tuple3))

tuple3 = "b, "
print(type(tuple3))

tuple8 = (50, 100, 150, 200, 250)
# tuple8[1] = 600
print(tuple8)

tuple8_New = (25,)+ tuple8[1:]
print(tuple8_New)

print(tuple8[:4]+(300,))
print(tuple8[:]+(350,))

length = len(tuple8)
print(length)

print(tuple8[length-1])

dars = ("math", "physics", "Arabic")
dars1 = ("math1", "physics1", "Arabic1")
dars1 = (("math1","math2"),("physics1","physics2"))
print(dars1)

dars2 = ("math1",("book1")),("math2",("book2")),("physics1","physics2")
print(dars2[1])
print(dars2[1][0])
print(dars2[1][0][2])
print(dars2[1][0][-3])


# methods for tuples

t1 = ("a", "b", "c")
print(t1.index("b"))
print(t1.index("c"))
print(t1.count("b"))
print(t1.count("m"))
# print(t1.index("m")) #error result

t2 = ("a", "b", "c", "d")
print(len(t2))

first,second,third,fourth = t2

print(t2[1])

print(second)
