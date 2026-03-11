import array as arr

array_num = arr.array('i',[1,2,3,4,3,5,3])
print("Orginal array: "+str(array_num))

print("Number of occurence of the number 3 in the said array: ",str(array_num.count(3)))

array_num.reverse()
print("Reversed array is: ",array_num)