
import numpy 
import matplotlib.pyplot as plt

import math
import random

a = numpy.random.normal(loc=5.0, scale=1.0, size=1000)
b = numpy.random.normal(loc=10.0, scale=2.0, size=1000)
plt.scatter(a ,b)
plt.show()


x = np.random.normal(loc =0.0, scale= 5.0, size=250)
plt.hist(x, bins=100)
plt.show()



sett = [54,65,67,47,65,45,55,65]
yooh = np.random.uniform(loc=0.0, high=5.0, size=250)
plt.hist(yooh, bins= 10)
plt.show()
i = numpy.mean(sett)
v = numpy.std(sett)
x = numpy.var(sett)
z = numpy.percentile(sett, 75)
print(i)
print(v)
print(x)
print(z)


a = 3.14; print(a); b = int(a); print(b)

print(math.floor(a)); print(math.log10(a))
print(random.choice([4,5,56,45,5]))
print(random.random())
print(math.sin(0))
print(math.hypot(3.4))
print(math.pi)


var = ('Hello world!')
print('Hello \nBBIT')
print(var*5)
print("Var[-1]", var[-1])
print("Var[1:5]", var[1:5])
print("Var[-1]", var[-1])
print("Updated string", var[:6] + 'python')
print('my name is %s and am a %s with %s yrs experience' % ('Arnold', 'software developer', '65'))
print(len(var))
print(max(var))
print(min(var))


list1 = ['physcs', 'chemistry', 1997, 2000]
print(list1)
print('list[0]', list1[0])
print('list[-4]', list1[-4])
print('list[1:5]', list1[1:5] )
list1[-1]=2005 
print(list1)
del list1[2]
print(list1)

print(len(list1)); print(list1+[45,56,76]); print(list1*5)

if(30 in [1,2,3]): print('Trues')
else: print('False')

for x in list1: print(x)
num = [78, 89, 896]; print(max(num)); print(min(num))
num.append(40000); print(num)





