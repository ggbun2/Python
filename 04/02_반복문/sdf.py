#!/usr/bin/python3

def create_max_min(c):
    # input: list(c)
    # input: int(max), int(min)
    # funtions:

    citys_len = []
    for city in c:
         citys_len.append(len(city))

    city_char_long_len = max(citys_len)  # 8
    city_char_short_len = min(citys_len) # 5
    return city_char_long_len, city_char_short_len


def create_long_short(city_char_long_len, city_char_short_len, citys):
    # input:
    # output:
    # funtions:

    city_char_long = []
    city_char_short = []
    for city in citys:

        if len(city) == city_char_long_len:
            city_char_long.append(city)
        elif len(city) == city_char_short_len:
            city_char_short.append(city)

    print("Long Name City : ", ' '.join(city_char_long))
    print("Short Name City: ", ', '.join(city_char_short))


def main():
    citys = ['seoul', 'daejeon', 'kimpo', 'suncheon', 'pusan']
    city_char_long_len, city_char_short_len = create_max_min(citys)
    print(city_char_long_len, city_char_short_len)
    #-> input()

    # city_char_long = []
    # city_char_short = []
    # for city in citys:
    #     # print(city)
    #     if len(city) == city_char_long_len:
    #         city_char_long.append(city)
    #     elif len(city) == city_char_short_len:
    #         city_char_short.append(city)
    # # print(city_char_long, city_char_short)
    #
    # print("Long Name City : ", ' '.join(city_char_long))
    # print("Short Name City: ", ', '.join(city_char_short))
    create_long_short(city_char_long_len, city_char_short_len, citys)


if __name__ == '__main__':
        main()