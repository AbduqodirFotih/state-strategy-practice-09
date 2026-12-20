# ST1 · State · easy: a traffic light (Python)
# Run: python3 st1_light.py        (Python 3.8 or newer, nothing to install)
# Edit only the YOUR CODE parts. Run again until every line says PASS.


# ======================= TODAY'S CODE (works, but look at it) ===========
# The rules for each colour are spread over several functions. Night mode
# (a blinking yellow) would mean editing every one of them.
def next_legacy(color):
    if color == "green":
        return "yellow"
    if color == "yellow":
        return "red"
    if color == "red":
        return "green"
    raise ValueError("unknown color: " + color)


def can_go_legacy(color):
    return color == "green"


# ======================= YOUR CODE ======================================
# Every state has: name, can_go() and next(), which returns the NEXT state.
class Green:
    """An example state (given)."""
    name = "green"

    def can_go(self):
        return True

    def next(self):
        return Yellow()


class Yellow:
    """Can't go; after yellow comes red."""
    name = "yellow"

    def can_go(self):
        # TODO 1: can cars go on yellow? return True or False.
        return False

    def next(self):
        # TODO 1: return the state that comes after yellow (Red()).
        return Red()


class Red:
    """Can't go; after red comes green."""
    name = "red"

    def can_go(self):
        # TODO 2: can cars go on red?
        return False

    def next(self):
        # TODO 2: return the state that comes after red (Green()).
        return Green()


class TrafficLight:
    """The context: it keeps the current state and passes the calls on to it."""

    def __init__(self):
        self.state = Red()

    def color(self):  # given
        return self.state.name

    def can_go(self):
        """Ask the state whether cars can go."""
        # TODO 3: ask the current state: return self.state.can_go().
        return self.state.can_go()

    def change(self):
        """Move on to the next colour: the state decides which one."""
        # TODO 3: replace self.state with what self.state.next() returns.
        self.state = self.state.next()


class Blinking:
    """STRETCH: night mode. A blinking yellow: cars may go carefully, and
    next() stays blinking."""
    name = "blinking yellow"

    def can_go(self):
        # STRETCH: cars may go carefully: True.
        return True

    def next(self):
        # STRETCH: stay blinking: return self.
        return self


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
        y = Yellow()
        eq(False, y.can_go())
        eq("red", y.next().name)
    check("1. Yellow: can't go, then red", False, t1)

    def t2():
        r = Red()
        eq(False, r.can_go())
        eq("green", r.next().name)
    check("2. Red: can't go, then green", False, t2)

    def t3():
        light = TrafficLight()
        seen = [light.color()]
        for _ in range(3):
            light.change()
            seen.append(light.color())
        eq(["red", "green", "yellow", "red"], seen)
    check("3. the light changes by itself: red, green, yellow, red", False, t3)

    def t4():
        light = TrafficLight()
        eq(False, light.can_go())
        light.change()
        eq(True, light.can_go())
        light.change()
        eq(False, light.can_go())
    check("4. can_go follows the current state", False, t4)

    def t5():
        light = TrafficLight()
        color = "red"
        for _ in range(6):
            eq(color, light.color())
            eq(can_go_legacy(color), light.can_go())
            light.change()
            color = next_legacy(color)
    check("5. the same colours and rules as today's code", False, t5)

    def t6():
        light = TrafficLight()
        light.state = Blinking()
        eq(True, light.can_go())
        light.change()
        light.change()
        eq("blinking yellow", light.color())
    check("6. stretch: night mode", True, t6)
    summary()


if __name__ == "__main__":
    run()
