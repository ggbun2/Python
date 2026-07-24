# # yes/no vksquf
# import sys
#
# choice = input('Enter your choice(y/n): ')
# # print(choice)
#
# #print(choice.lower().startswith('y'))
#
# if choice.lower().startswith('y'):
#     print("[ OK ] YES")
# else:
#     print("[ FAIL ] NO")
# string = "Step by step goes a long way."
#
# print(string.count('e'))
#
# print(string[string.index('g')])
#
# print(''.join(string.split()))

# Moon="""
# My fellow Koreans, I am grateful to you all. I bow my head in deep appreciation for the choice of you‚ the people. Today‚ serving as President in the 19th presidential term of the Republic of Korea, I take the first step toward a new Korea. My shoulders are now burdened with heavy mandates entrusted to me by the people‚ and my heart is burning with enthusiasm to create the kind of country that we have never been able to live in before. My head is now filled with blueprints for ushering in a new world characterized by unity and coexistence.
# """
#
# print(Moon.count('Korea'))
#
# print(Moon.index('K'))
#
# #print(Moon.split(' '))
#
# mylist = Moon.split(' ')
# print(' '.join(mylist))
#
# print(Moon.replace('Korea', 'corea'))
#a = {'one':1, 'two':2, 'three':3, 'four':4, 'five':5}

# for i in a:
#     # print(i, a[i])
#     if a[i] == 4:
#         print(i)
# for k,v in a.items():
#     # print(k, v)
#     if v ==4:
#         print(k)
        
#print(a['name'])

# for i in range (1, 11, 2):
#     print(i)


#def max_min_len(citys):
    # input: list(citys)
    # output: int(max), int(min)
    # functions:
    #   * citys list를 입력으로 받아서
    #   * 최대로 큰자를 찾아서 값과
    #   * 최소로 작은수를 찾아서
    #   * 리턴한다.
    # print(citys)
    #
#     result = []
#     for i in citys:
#     #     print(i, len(i))
#         result.append(len(i))
#     # #print(result)
#     maxn = max(result)
#     minn = min(result)
#     # #print(maxnum, minnum)
#     #
#     return maxn, minn
#
# def long_short_cities(maxn, minn, citys):
#     # input: int(maxn), int(minn), list(citys)
#     # output: list(longcity), list(shortcity)
#     # functions:
#     #print(maxn, minn, citys)
#     longcity = []
#     shortcity = []
#     for i in citys:
#         # print(i, len(i))
#         if len(i) == maxn:
#             longcity.append(i)
#         elif len(i) == minn:
#             shortcity.append(i)
#     #print(longcity, shortcity)
#     return longcity, shortcity
#
# def outputform(lcity, scity):
#     # input: list(lcity), list(scity)
#     # output: 최종출력폼
#     # functions:
#     print(lcity, scity)
#     print(f"Long Name City : {', '.join(lcity)}")
#     print(f"Short Name City: {', '.join(scity)}")
#
# def main():
#     cities = ['seoul', 'daejeon', 'kimpo', 'suncheon', 'pusan']
#     # 1) 글자수 큰값, 작은값 찾기
#     # temp = [5, 7, 5, 8, 5]
#     maxnum, minnum = max_min_len(cities)
#     print(maxnum, minnum)

    # 2) Short, long cities
    # longlist, shortlist = long_short_cities(maxnum, minnum, cities)
    # print(longlist, shortlist)

    # 3) output format 맞추기
#     outputform(longlist, shortlist)
# if __name__ == '__main__':
#     main()

# import math
# print(math.pi)

# import calendar
# calendar.prmonth(2026, 8)

# fd = open('t.txt', 'w')
# fd.write('hello world')
# fd.close()
#
# fd = open('t.txt', 'a')
# for i in range(1,11):
#     #print(i)
#     data=  f"{i}번째 줄\n"
#     fd.write(data)
# fd.close()

#--------------------------------------------
# content = """Hello! Welcome to demofile.txt
# This file is for testing purposes.
# Good Luck!"""
#
# file = 't.txt'
# fd = open(file, 'w')
# fd.write(content)
# fd.close()
#
# print(open(file).read())
# print("--------------------------------------")

# fd = open(file)
# # while True:
# #     line =fd.readline()
# #     if not line:
# #         break
# #     print(line.rstrip())
# print(fd.read())
# fd.close()

# import os
# os.remove(file)

# class Singer:
#
#     def sing(self):
#         return "lalala~~"
#
#
# k = Singer()
# print(k.sing())
#
# p = Singer()
# print(p.sing())


# class Myclass:
#     x = 5
# p1 =Myclass
# print(p1.x)

class Person:
    #name =''
    #age = ''
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def myfun(self):
        print(f"Hello my name is {self.name}")
        print(f"I'm {self.age} years old.")

p1 = Person('John', age = 28)
print(p1.name, p1.age)
p1.myfun()
