filenames = ['intra.h', 'intra.c', 'input.txt', 'run.py']

results = []
for name in filenames:
    #print(name, name.split('.')[-1])
    fileext= name.split('.')[-1]
    if fileext == 'h' or fileext == 'c':
        results.append(name)
print(results)