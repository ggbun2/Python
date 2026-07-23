numbers = [1, 2, 3, 4, 5, 3, 2, 9, 10, 3]

numbers.remove(3)
print(numbers)

output2= []
for i in numbers:
    if i != 3:
        output2.append(i)
print(output2)
