# filename = input('filename: ')
#
# #filename = 'report.docx'
# extension = filename.split('.')[-1]
#
# print(f"extension: {extension}")

sentence = 'Be happy!'
#print(sentence.split())
#outputs = []
# for char in sentence:
#     outputs.append(char)
#print(outputs)

#print([char for char in sentence])

# myin = [1,2,3]

# myout = []
# for i  in myin:
#     #print(i, i*i)
#     myout.append(i*i)
# print(myout)


#myout =[1, 4, 9]

# print([i*i for i in myin])

# phone = [ 'Samsung', 'Apple', 'Xiaomi', 'TRANSSION', 'VIVO', 'OPPO' ]
# print(f"{phone.index('Samsung')+1}등입니다.")
#
# print(f"2등: {phone[1]}")
#
# phone.remove('OPPO')
# print(phone)
#
# del phone[0:2]
# print(phone)

면류 = ["짜장면", "짬봉", "우동", "울면"]
식사류 = ["짜장밥", "짬봉밥", "볶음밥"]
세트메뉴 = [["탕수육","짜장면", "짜장면"],
          ["탕수육", "잡채", "물만두"]]
면류.append('간짜장')
print(면류)

면류.remove('우동')
면류.insert(2, '사천짜장')
print(면류)

print(len(면류) + len(식사류))

면류.sort(reverse=True)
print(면류)

식사류.sort(reverse=True)
print(식사류)

세트메뉴.append(["탕수육", "고추잡채", "짬봉"])
print(세트메뉴)