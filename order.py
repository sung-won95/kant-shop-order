# 쇼핑몰 주문 처리기
# TODO를 1번부터 순서대로 채워 보세요. 자세한 설명은 문제.md에 있습니다.

products = {
    "키보드": {"price": 30000, "stock": 5},
    "마우스": {"price": 15000, "stock": 3},
    "모니터": {"price": 200000, "stock": 2},
    "이어폰": {"price": 50000, "stock": 4},
}

orders = [
    {"id": 1, "name": "철수", "items": {"키보드": 1, "마우스": 2}},
    {"id": 2, "name": "영희", "items": {"모니터": 1}},
    {"id": 3, "name": "민수", "items": {"마우스": 2, "이어폰": 1}},
    {"id": 4, "name": "철수", "items": {"이어폰": 2}},
    {"id": 5, "name": "지수", "items": {"모니터": 2, "키보드": 1}},
    {"id": 6, "name": "영희", "items": {"키보드": 2, "마우스": 1}},
]

print("=== 1. 주문별 금액 ===")
# TODO 1. 주문마다 금액(가격 x 수량의 합)을 구해 출력하세요.
for order in orders:
    amount = 0  # 주문마다 0부터 다시 시작
    for name in order["items"]:
        qty = order["items"][name]
        price = products[name]["price"]
        amount = amount + price * qty
    print(f"{order['id']}번 주문: {amount}원")


print("=== 2. 할인 적용 ===")
# TODO 2. 주문 금액이 100,000원 이상이면 10% 할인한 금액을,
#         아니면 원래 금액을 출력하세요.
for order in orders:
    amount = 0
    for name, qty in order["items"].items():  # 키와 값을 한 번에 꺼냄
        amount += products[name]["price"] * qty
    if amount >= 100000:
        amount -= amount // 10  # 10% 할인
    print(f"{order['id']}번 주문: {amount}원")


print("=== 3. 상품별 주문 수량 ===")
counts = {}  # 예: {"키보드": 4, ...}
# TODO 3. 상품별로 주문된 수량을 모두 더해 counts에 저장하고 출력하세요.
for order in orders:
    for name, qty in order["items"].items():
        if name not in counts:
            counts[name] = 0
        counts[name] += qty
for name, count in counts.items():
    print(f"{name}: {count}개")


print("=== 4. 고객별 총 주문액 ===")
totals = {}  # 예: {"철수": 160000, ...}
# TODO 4. 고객별로 주문 금액(할인 전)을 모두 더해 totals에 저장하고 출력하세요.
for order in orders:
    amount = 0
    for name, qty in order["items"].items():
        amount += products[name]["price"] * qty
    customer = order["name"]
    if customer not in totals:
        totals[customer] = 0
    totals[customer] += amount
for customer, total in totals.items():
    print(f"{customer}: {total}원")


print("=== 5. 주문액 순위 ===")
ranked = []  # 이미 순위를 출력한 고객 이름
# TODO 5. totals를 이용해 총 주문액이 큰 순서로 고객을 출력하세요.
for rank in range(1, len(totals) + 1):
    top = None
    for customer in totals:
        if customer in ranked:
            continue  # 이미 순위를 매긴 고객은 건너뜀
        if top is None or totals[customer] > totals[top]:
            top = customer
    ranked.append(top)
    print(f"{rank}위 {top}: {totals[top]}원")


print("=== 6. 주문 처리 ===")
# TODO 6. 1번 주문부터 재고를 확인하며 처리하세요.
#         모든 상품의 재고가 충분하면 재고를 줄이고 "성공"을,
#         하나라도 부족하면 재고를 그대로 두고 "취소"를 출력하세요.
for order in orders:
    ok = True
    for name, qty in order["items"].items():  # 1) 재고 확인만
        if products[name]["stock"] < qty:
            ok = False
    if ok:
        for name, qty in order["items"].items():  # 2) 모두 충분할 때만 차감
            products[name]["stock"] -= qty
        print(f"{order['id']}번 주문: 성공")
    else:
        print(f"{order['id']}번 주문: 취소")


print("=== 7. 남은 재고 ===")
# TODO 7. 주문 처리가 끝난 뒤 상품별로 남은 재고를 출력하세요.
for name, info in products.items():
    print(f"{name}: {info['stock']}개")
