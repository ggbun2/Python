import os
# 파일 내용
data = """id,name,pass
1,lee,soldesk1.
2,kim,soldesk2.
3,park,soldesk3."""

# 1) 파일 생성
file = 'test.csv'
with open(file, 'w') as fd:
    fd.write(data)

# 2) 파일 확인
with open(file) as fd:
    print(fd.read())

print('*' *50)

# 3) 파일 편집

output = []
with open(file) as fd:
    for line in fd.readlines():
        # -> print(line) ; input()
        line = line.rstrip()
        line_list = line.split(',')
        # -> print(line_list) ;input()
        # print(line_list[0], line_list[2])
        if line_list[0] == '3':
            line_list[2] = 'pass1.'
        #print(line_list)
        output.append(line_list)

#print(output)
# 4) 새로운 파일에 쓰기
file2 = 'test2.csv'
with open(file2, 'w') as fd2:
    for line in output:
        fd2.write(','.join(line) + '\n')

print(open(file2).read())

# 5) 파일 삭제
os.remove(file)
os.remove(file2)