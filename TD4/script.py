# question 1
import numpy as np

# question 2
print("qu2 : version ", np.version.version)

# question 3
qu3 = np.arange(5, 39)
print("qu3:\n", qu3)

# question 4
qu4 = np.random.randint(10, size=(3, 3))
print("qu4 :\n", qu4)

# question 5
qu5 = np.array([1, 2, 0, 0, 4, 0])
bool_index = qu5 != 0
filter_arrayqu5 = qu5[bool_index]
print("qu5 :\n", filter_arrayqu5)

# question 6
qu6 = np.random.rand(10, 10)
max_qu6 = np.amax(qu6)
min_qu6 = np.amin(qu6)
print("qu6 :\n", "max:", max_qu6, "\n min: ", min_qu6)

# question 7
qu7 = np.random.rand(10, 1)
max_index = np.argmax(qu7)
copy_qu7 = qu7
copy_qu7[max_index] = 0
print("qu7 :\n", qu7, "\n index à modif :", max_index, "\n modif array : \n", copy_qu7)

# question 8
qu8 = np.random.randint(10, size=(2, 2))
moyenne_qu8 = np.average(qu8, axis=1)
print("qu8 :\n", qu8)
print("moyenne:", moyenne_qu8)

