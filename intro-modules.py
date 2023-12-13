import statistics
import math
import random
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import scipy
from scipy.integrate import quad
from statistics import mean


x = [2, 5, 9, 12]
print(mean(x))

data = [34, 55, 42, 12, 19, 15]
x1 = statistics.mean(data)
print(x1)

data = [34, 55, 42, 12, 19, 15]
x2 = statistics.pstdev(data)
print(x2)

x3 = math.sqrt(4)
print(x3)

x4 = random.random()
print(x4)

x5 = random.uniform(10, 45)
print(x5)

x6 = random.randint(10, 45)
print(x6)

name = ["reza", "ahmad", "sasan", "ali"]
x7 = random.choice(name)
print(x7)

data = [1, 4, 7, 9, 12]
data1 = np.array(data)
print(data1)


x8 = np.array([1, 3, 7, 9, 11])
y8 = np.array([2, 4, 6, 3, 8])

# plt.plot(x8,y8)
# plt.show()

# plt.plot(x8,y8,marker="*")
# plt.show()

x = np.array(["a", "b", "c"])
y = np.array([4, 7, 9])
plt.bar(x,y)
plt.show()

data = {"date":[2, 4, 9, 13], "temp":[30, 28, 31, 25]}
df = pd.DataFrame(data)
write = pd.ExcelWriter("dddd.xlsx", engine="xlsx")
df.to_excel(write,sheet_name="sheet1")
write.save()

x = pd.read_excel("dddd.xlsx", index_col=0)
print(x)

def f(x) :
  return x
I = scipy.integrate.quad(f, 0, 1)
print(I)

def f(x) :
  return x
I = quad(f, 0, 1)
print(I)