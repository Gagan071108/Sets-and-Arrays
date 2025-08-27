import array as arr

array_num = arr.array('i', [1, 3, 5, 3, 7, 9, 3])
print("Original array: "+str(array_num))

print("Number of occurences of te number 3 in the said array: "+str (array_num.count(9)))

array_num.reverse()
print("Reverse the order of the items:")
print(str(array_num))