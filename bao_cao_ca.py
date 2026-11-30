import timeit

DRINKS = ["Cà phê sữa đá", "Trà đào cam sả", "Bạc xỉu", "Trà sữa oolong", "Cold brew"]
SAMPLE_ORDERS = [
    ["TCH0001", "Bạc xỉu", 2], ["TCH0002", "Trà đào cam sả", 1], ["TCH0003", "Cà phê sữa đá", 3],
    ["TCH0004", "Bạc xỉu", 1], ["TCH0005", "Trà đào cam sả", 3], ["TCH0006", "Cold brew", 1],
]


def make_orders():
    return [o[:] for o in SAMPLE_ORDERS]


def make_big_orders(n):
    return [[f"TCH{k + 1:04d}", f"Món {(k * 7) % 30}", 1 + k % 4] for k in range(n)]


def report_slow(orders, top):
    drinks = []
    for order in orders:
        if order[1] not in drinks:
            drinks = drinks + [order[1]]
    best, best_cups = None, 0
    for drink in drinks:
        cups = 0
        for order in orders:
            if order[1] == drink:
                cups += order[2]
        if cups > best_cups:
            best, best_cups = drink, cups
    total = 0
    for order in orders:
        total += order[2]
    recent = []
    for order in orders:
        recent.insert(0, order[0])
    while len(recent) > top:
        recent.pop()
    return total, len(drinks), best, best_cups, recent


def report_fast(orders, top):
    drinks = []
    counts = []
    total = 0

    for order in orders:
        drink = order[1]
        cups = order[2]
        total += cups

        drink_index = -1
        for i in range(len(drinks)):
            if drinks[i] == drink:
                drink_index = i
                break

        if drink_index == -1:
            drinks.append(drink)
            counts.append(cups)
        else:
            counts[drink_index] += cups

    best = None
    best_cups = 0

    for i in range(len(drinks)):
        if counts[i] > best_cups:
            best = drinks[i]
            best_cups = counts[i]

    recent = []
    if top > 0:
        i = len(orders) - 1
        while i >= 0 and len(recent) < top:
            recent.append(orders[i][0])
            i -= 1

    return total, len(drinks), best, best_cups, recent


def next_code(orders):
    return "TCH" + str(len(orders) + 1).zfill(4)


def add_order(orders, drink_text, cups_text):
    try:
        drink_index = int(drink_text.strip())
    except (ValueError, AttributeError):
        raise ValueError("Món phải là số từ 1 đến 5")

    if drink_index < 1 or drink_index > 5:
        raise ValueError("Món phải là số từ 1 đến 5")

    try:
        cups = int(cups_text.strip())
    except (ValueError, AttributeError):
        raise ValueError("Số ly phải là số nguyên từ 1 đến 20")

    if cups < 1 or cups > 20:
        raise ValueError("Số ly phải là số nguyên từ 1 đến 20")

    order = [next_code(orders), DRINKS[drink_index - 1], cups]
    orders.append(order)
    return order


def find_order(orders, code):
    code = code.strip().upper()
    for order in orders:
        if order[0].upper() == code:
            return order
    return None


def benchmark(sizes, number=1):
    results = []

    for n in sizes:
        orders = make_big_orders(n)
        old_time = timeit.timeit(lambda: report_slow(orders, 3), number=number)
        new_time = timeit.timeit(lambda: report_fast(orders, 3), number=number)
        results.append((n, old_time * 1000 / number, new_time * 1000 / number))

    return results
