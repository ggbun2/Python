import json

file = 'seoul.json'
fd = open(file)
python_dict = json.load(fd)
print(python_dict)

python_dict['park'] = 'jongro'
print(python_dict)

otherfile = 'seoul2.json'
fd2 = open(otherfile, 'w')
json.dump(python_dict, fd2)

fd2.close()
fd.close()

print(open(otherfile).read())