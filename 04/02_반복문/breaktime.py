# 1. 자판기 초기 상태 설정
coffee_stock = 5  # 남은 커피 개수 (초기값: 5개)
coffee_price = 300  # 커피 1개 가격

print("=== ☕ 커피 자판기 작동을 시작합니다 ===")

# 2. 반복구문으로 자판기 동작
while True:
    # 현재 머신 상태 표시
    print("\n----------------------------------")
    print(f"현재 남은 커피 개수: {coffee_stock}개")
    print("----------------------------------")

    # 예외 처리: 커피가 다 떨어지면 고장(재고 부족)으로 판단하고 종료
    if coffee_stock <= 0:
        print("[경고] 커피 재고가 소진되었습니다. 자판기 작동을 중단합니다.")
        break

    # 사용자 입력 받기
    try:
        money = int(input("돈을 넣으세요 (원): "))
        coffee = int(input("원하는 커피 개수를 입력하세요: "))
    except ValueError:
        print("[오류] 숫자만 입력해주세요. 처음으로 돌아갑니다.")
        continue

    # 필요 금액 계산
    total_price = coffee_price * coffee

    # [조건 1] 자판기에 남은 커피보다 더 많은 개수를 요구한 경우
    if coffee > coffee_stock:
        print(f"[안내] 죄송합니다. 남은 커피는 {coffee_stock}개뿐입니다.")
        print(f"커피 0개와 거스름돈 {money}원을 돌려줍니다.")

    # [조건 2] 돈이 부족한 경우 (200원 넣고 1개 요청한 경우 등)
    elif money < total_price:
        print(f"[안내] 돈이 부족합니다. (필요 금액: {total_price}원)")
        print(f"커피 0개와 거스름돈 {money}원을 돌려줍니다.")

    # [조건 3] 정상 구매 가능한 경우
    else:
        change = money - total_price  # 거스름돈 계산
        coffee_stock -= coffee  # 남은 커피 재고 차감

        print(f"커피 {coffee}개와 거스름돈 {change}원을 줍니다.")

print("=== 커피 자판기 영업 종료 ===")