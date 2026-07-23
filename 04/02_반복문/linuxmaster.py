marks = [90, 25, 67, 45, 80]

for num,mark in enumerate(marks):
    #print(num+1, mark)
    if mark >=60:
        print(f'{num+1}번 학생: [ OK ] 합격')
    else:
        print(f'{num+1}번 학생: [ FAIL ] 불합격')