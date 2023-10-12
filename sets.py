set1 = {2,3,5,7}
# print(set1[2]) #error

list1 = ["a", "b", "c", "d"]
list1_set = set(list1)

print(list1_set)

print(type(list1))
print(type(list1_set))

# methods for sets
list1_set.copy()
list1_set.add("x")
list1_set.remove("x")
list1_set.discard("x")
list1_set.pop()
list1_set.update("x")
list1_set.clear()

list1 = ["a", "b", "c", "d"]
list1_set = set(list1)

list2 = {"a", "b", "ff"}

list1_set.isdisjoint(list2)
list1_set.issubset(list2)
list1_set.issuperset(list2)
list1_set.union(list2)
list1_set.intersection(list2)
list1_set.difference(list2)
list1_set.symmetric_difference(list2)
