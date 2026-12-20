# ST2 · State · easy: an order's status (Python)
# Run: python3 st2_order.py        (Python 3.8 or newer, nothing to install)
# Edit only the YOUR CODE parts. Run again until every line says PASS.


# ======================= TODAY'S CODE (works, but look at it) ===========
# Every action checks the status with its own chain of ifs. The rules for
# ONE status are spread over three methods, and one case is wrong:
# cancelling a cancelled order says "already shipped".
class LegacyOrder:
    def __init__(self):
        self.status = "new"

    def pay(self):
        if self.status == "new":
            self.status = "paid"
            return "paid"
        if self.status == "cancelled":
            return "order is cancelled"
        return "already paid"

    def ship(self):
        if self.status == "paid":
            self.status = "shipped"
            return "shipped"
        if self.status == "new":
            return "can't ship: not paid yet"
        if self.status == "cancelled":
            return "order is cancelled"
        return "already shipped"

    def cancel(self):
        if self.status == "new":
            self.status = "cancelled"
            return "cancelled"
        if self.status == "paid":
            self.status = "cancelled"
            return "cancelled, money returned"
        return "can't cancel: already shipped"


# ======================= GIVEN: do NOT edit =============================
class Order:
    """The context: it keeps the current state and passes every action on to
    it. A state's method gets the order, so it can switch it to the next state."""

    def __init__(self):
        self.state = NewOrder()

    def status(self):
        return self.state.name

    def pay(self):
        return self.state.pay(self)

    def ship(self):
        return self.state.ship(self)

    def cancel(self):
        return self.state.cancel(self)


class NewOrder:
    """An example state."""
    name = "new"

    def pay(self, order):
        order.state = PaidOrder()
        return "paid"

    def ship(self, order):
        return "can't ship: not paid yet"

    def cancel(self, order):
        order.state = CancelledOrder()
        return "cancelled"


# ======================= YOUR CODE ======================================
class PaidOrder:
    """pay → "already paid"; ship → shipped state, "shipped";
    cancel → cancelled state, "cancelled, money returned"."""
    name = "paid"

    def pay(self, order):
        # TODO 1: return "already paid".
        return "already paid"

    def ship(self, order):
        # TODO 1: order.state = ShippedOrder(); return "shipped".
        order.state = ShippedOrder()
        return "shipped"

    def cancel(self, order):
        # TODO 1: order.state = CancelledOrder(); return "cancelled, money returned".
        order.state = CancelledOrder()
        return "cancelled, money returned"


class ShippedOrder:
    """pay → "already paid"; ship → "already shipped";
    cancel → "can't cancel: already shipped". It stays shipped."""
    name = "shipped"

    def pay(self, order):
        # TODO 2: return "already paid".
        return "already paid"

    def ship(self, order):
        # TODO 2: return "already shipped".
        return "already shipped"

    def cancel(self, order):
        # TODO 2: return "can't cancel: already shipped".
        return "can't cancel: already shipped"


class CancelledOrder:
    """Every action answers "order is cancelled". It stays cancelled."""
    name = "cancelled"

    def pay(self, order):
        # TODO 3: return "order is cancelled".
        return "order is cancelled"

    def ship(self, order):
        # TODO 3: return "order is cancelled".
        return "order is cancelled"

    def cancel(self, order):
        # TODO 3: return "order is cancelled".
        return "order is cancelled"


class DeliveredOrder:
    """STRETCH: a new state. pay → "already paid"; ship → "already delivered";
    cancel → "can't cancel: already delivered"."""
    name = "delivered"

    def pay(self, order):
        # STRETCH: return "already paid".
        return "already paid"

    def ship(self, order):
        # STRETCH: return "already delivered".
        return "already delivered"

    def cancel(self, order):
        # STRETCH: return "can't cancel: already delivered".
        return "can't cancel: already delivered"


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
        o = Order()
        eq("paid", o.pay())
        eq("already paid", o.pay())
        eq("shipped", o.ship())
        eq("shipped", o.status())
    check("1. paid: pay again, then ship", False, t1)

    def t2():
        o = Order()
        o.pay()
        eq("cancelled, money returned", o.cancel())
        eq("cancelled", o.status())
    check("2. paid: cancel returns the money", False, t2)

    def t3():
        o = Order()
        o.pay()
        o.ship()
        eq("can't cancel: already shipped", o.cancel())
        eq("already shipped", o.ship())
        eq("already paid", o.pay())
        eq("shipped", o.status())
    check("3. shipped: can't cancel, can't ship twice", False, t3)

    def t4():
        o = Order()
        o.cancel()
        eq("order is cancelled", o.pay())
        eq("order is cancelled", o.ship())
        eq("order is cancelled", o.cancel())
        eq("cancelled", o.status())
    check("4. cancelled: every action says so", False, t4)

    def t5():
        old = LegacyOrder()
        old.cancel()
        eq("can't cancel: already shipped", old.cancel())
        o = Order()
        o.cancel()
        eq("order is cancelled", o.cancel())
    check("5. today's wrong message is gone", False, t5)

    def t6():
        o = Order()
        o.state = DeliveredOrder()
        eq("already paid", o.pay())
        eq("already delivered", o.ship())
        eq("can't cancel: already delivered", o.cancel())
        eq("delivered", o.status())
    check("6. stretch: a new state, Delivered", True, t6)
    summary()


if __name__ == "__main__":
    run()
