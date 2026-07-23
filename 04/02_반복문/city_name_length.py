cities = ['seoul', 'daejeon', 'kimpo', 'suncheon', 'pusan']

print(f"Long Name City : {max(cities, key=len)}")
#print(Long_Name_City)

min_len = len(min(cities, key=len))
result = []
for city in cities:
    if len(city) == min_len:
        result.append(city)
cities_string = ", ".join(result)
print(f"Short Name City : {cities_string}")







tmp = [len(x) for x in cities]
maxlen = max(tmp) # 8
minlen = min(tmp) # 5
print(maxlen, minlen)

long_city = []
short_city = []
for city in cities:
    #print(city, len(city))
    if len(city) ==maxlen:
        long_city.append(city)
    elif len(city) == minlen:
        short_city.append(city)

# print(long_city, short_city)
print(f"Long_Name_City: {''.join(long_city)}")
print(f"Short_Name_City: {', '.join(short_city)}")
