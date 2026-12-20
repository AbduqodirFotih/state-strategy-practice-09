# SG1 · Strategy · easy: the delivery price (Python)
# Run: python3 sg1_delivery.py        (Python 3.8 or newer, nothing to install)
# Edit only the YOUR CODE parts. Run again until every line says PASS.


# ======================= TODAY'S CODE (works, but look at it) ===========
# Every delivery method is an if in one function. A new method (a drone, a
# partner courier) means editing it, and the method is a string: a typo
# fails only when a customer taps it.
def delivery_price_legacy(method, km):
    if method == "courier":
        return 10000 + km * 1000
    if method == "pickup":
        return 0
    if method == "express":
        return 25000 + km * 2000
    raise ValueError("unknown method: " + method)


# ======================= YOUR CODE ======================================
# Every strategy has a name and price(km), in so'm.
class Courier:
    """An example strategy (given)."""
    name = "courier"

    def price(self, km):
        return 10000 + km * 1000


class Pickup:
    """Pickup from the shop: free, however far."""
    name = "pickup"

    def price(self, km):
        # TODO 1: pickup is free, however far: return 0.
        return 0


class Express:
    """Express: 25 000 so'm plus 2 000 so'm per km."""
    name = "express"

    def price(self, km):
        # TODO 2: 25000 + km * 2000.
        return 25000 + km * 2000


class Checkout:
    """The context: it holds ONE delivery strategy and uses it."""

    def __init__(self, delivery):  # given
        self.delivery = delivery

    def set_delivery(self, delivery):  # given: the user taps another method
        self.delivery = delivery

    def total(self, items_sum, km):
        """The items' sum plus the price of the chosen delivery."""
        # TODO 3: items_sum + the price from self.delivery (the chosen strategy).
        return items_sum + self.delivery.price(km)


def cheapest(options, km):
    """STRETCH: the cheapest strategy for this distance (the first one on a tie)."""
    # STRETCH: start with options[0]; keep any option with a LOWER price(km).
    best = options[0]
    for option in options[1:]:
        if option.price(km) < best.price(km):
            best = option
    return best


# ======================= CHECKS: do NOT edit ============================
_counts = {"pass": 0, "fail": 0, "skip": 0}


def eq(expected, actual):
    if expected != actual:
        raise AssertionError(f"expected <{expected!r}> but got <{actual!r}>")


def same(a, b, what):
    if a is not b:
        raise AssertionError(what)


def check(name, stretch, fn):
    try:
        fn()
        _counts["pass"] += 1
        print(f"PASS  {name}")
    except NotImplementedError as e:
        if stretch:
            _counts["skip"] += 1
            print(f"SKIP  {name} (stretch not done)")
        else:
            _counts["fail"] += 1
            print(f"FAIL  {name}  -> {e}")
    except Exception as e:
        _counts["fail"] += 1
        print(f"FAIL  {name}  -> {type(e).__name__}: {e}")


def summary():
    print()
    print(f"{_counts['pass']} passed, {_counts['fail']} failed, {_counts['skip']} skipped")


def run():
    def t1():
        eq(0, Pickup().price(0))
        eq(0, Pickup().price(30))
    check("1. Pickup is free", False, t1)

    def t2():
        eq(35000, Express().price(5))
    check("2. Express: 25 000 + 2 000 per km", False, t2)

    def t3():
        eq(115000, Checkout(Courier()).total(100000, 5))
    check("3. the checkout uses its strategy", False, t3)

    def t4():
        c = Checkout(Courier())
        c.set_delivery(Express())
        eq(135000, c.total(100000, 5))
        c.set_delivery(Pickup())
        eq(100000, c.total(100000, 5))
    check("4. switch the strategy while the app runs", False, t4)

    def t5():
        for s in [Courier(), Pickup(), Express()]:
            for km in [0, 3, 12]:
                eq(delivery_price_legacy(s.name, km), s.price(km))
    check("5. the same prices as today's code", False, t5)

    def t6():
        eq("pickup", cheapest([Courier(), Express(), Pickup()], 4).name)
        eq("courier", cheapest([Express(), Courier()], 4).name)
    check("6. stretch: cheapest", True, t6)
    summary()


if __name__ == "__main__":
    run()
