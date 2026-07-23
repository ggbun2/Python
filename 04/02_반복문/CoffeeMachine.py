import time
coffee = 5


while True:
    if not coffee:
        print('[ WARN ] 커피가 떨어졌습니다.')
        break
    money = int(input('[ INFO ] 돈을 넣어 주세요: '))
    if money == 300:
        print('[ OK ] 커피가 나왔습니다.')
        coffee -= 1
    elif money > 300:
        print('[ OK ] 커피가 나왔습니다.')
        print(f'[ INFO ] 거스름돈: {money - 300}')
        coffee -= 1
    else:
        print('[ INFO ] 5초간 잠시 대시')
        time.sleep(5)
        print('[ WARN ] 돈을 받아가세요.')
        coffee -= 1
    print()
    print(f'[ INFO ] 남은 커피개수: {coffee}')
    print('*'*40)
