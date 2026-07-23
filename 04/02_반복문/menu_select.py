prompt = """
1. add
2. del
3. list
4. quit

"""

# print(prompt)
# num = int(input('Enter number: '))

while True:
    print(prompt)
    num = int(input('Enter number: '))

    if num == 1:
        print('[ INFO ] ADD')
    elif num == 2:
        print('[ INFO ] DEL')
    elif num == 3:
        print('[ INFO ] LIST')
    elif num == 4:
        print('[ INFO ] QUIT')
        break
