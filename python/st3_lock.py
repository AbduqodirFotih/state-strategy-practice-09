# ST3 · State · easy: a smart door lock (Python)
# Run: python3 st3_lock.py        (Python 3.8 or newer, nothing to install)
# Edit only the YOUR CODE parts. Run again until every line says PASS.

# ======================= GIVEN: do NOT edit =============================
PIN = "1234"


class SmartLock:
    """The context: it keeps the current state and passes the calls on to it."""

    def __init__(self):
        self.state = Locked()

    def status(self):
        return self.state.name

    def enter_pin(self, pin):
        return self.state.enter_pin(self, pin)

    def lock(self):
        return self.state.lock(self)


class Unlocked:
    """An example state: open. Locking it starts a NEW Locked state."""
    name = "unlocked"

    def enter_pin(self, door, pin):
        return "already open"

    def lock(self, door):
        door.state = Locked()
        return "locked"


# ======================= TODAY'S CODE (works, but look at it) ===========
# One class, a status string and a counter of wrong PINs. Nobody resets the
# counter after a right PIN: two typos on Monday and one on Friday block the
# door.
class LegacyLock:
    def __init__(self):
        self.status = "locked"
        self.wrong = 0

    def enter_pin(self, pin):
        if self.status == "blocked":
            return "blocked: call the owner"
        if self.status == "unlocked":
            return "already open"
        if pin == PIN:
            self.status = "unlocked"
            return "unlocked"
        self.wrong += 1
        if self.wrong == 3:
            self.status = "blocked"
            return "blocked"
        return f"wrong pin, tries left: {3 - self.wrong}"

    def lock(self):
        if self.status == "unlocked":
            self.status = "locked"
            return "locked"
        if self.status == "blocked":
            return "blocked: call the owner"
        return "already locked"


# ======================= YOUR CODE ======================================
class Locked:
    """Locked keeps its OWN count of wrong PINs. Each new Locked starts at 0."""
    name = "locked"

    def __init__(self):
        self.wrong = 0

    def enter_pin(self, door, pin):
        """Right PIN: switch the door to Unlocked(), return "unlocked".
        Wrong PIN: count it. The 3rd wrong one switches to Blocked() and
        returns "blocked"; before that return "wrong pin, tries left: 2" (then 1)."""
        # TODO 1: pin == PIN? door.state = Unlocked(); return "unlocked".
        # Otherwise self.wrong += 1. If it is 3: door.state = Blocked(); return "blocked".
        # Else return f"wrong pin, tries left: {3 - self.wrong}".
        if pin == PIN:
            door.state = Unlocked()
            return "unlocked"
        self.wrong += 1
        if self.wrong == 3:
            door.state = Blocked()
            return "blocked"
        return f"wrong pin, tries left: {3 - self.wrong}"

    def lock(self, door):
        """Already locked: "already locked"."""
        # TODO 2: return "already locked".
        return "already locked"


class Blocked:
    """Every call answers "blocked: call the owner". It stays blocked."""
    name = "blocked"

    def enter_pin(self, door, pin):
        # TODO 3: return "blocked: call the owner".
        return "blocked: call the owner"

    def lock(self, door):
        # TODO 3: return "blocked: call the owner".
        return "blocked: call the owner"


def try_pins(door, pins):
    """STRETCH: enter the PINs one by one and return the list of answers."""
    # STRETCH: door.enter_pin(pin) for every pin; return the answers in a list.
    return [door.enter_pin(pin) for pin in pins]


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
        door = SmartLock()
        eq("unlocked", door.enter_pin("1234"))
        eq("unlocked", door.status())
    check("1. the right PIN opens the door", False, t1)

    def t2():
        door = SmartLock()
        eq("wrong pin, tries left: 2", door.enter_pin("0000"))
        eq("wrong pin, tries left: 1", door.enter_pin("1111"))
        eq("locked", door.status())
    check("2. a wrong PIN counts down", False, t2)

    def t3():
        door = SmartLock()
        door.enter_pin("0000")
        door.enter_pin("0000")
        eq("blocked", door.enter_pin("0000"))
        eq("blocked", door.status())
        eq("blocked: call the owner", door.enter_pin("1234"))
        eq("blocked: call the owner", door.lock())
    check("3. three wrong PINs block the door", False, t3)

    def t4():
        door = SmartLock()
        eq("already locked", door.lock())
        door.enter_pin("1234")
        eq("locked", door.lock())
        eq("already locked", door.lock())
    check("4. lock it again: already locked", False, t4)

    def t5():
        old = LegacyLock()
        for pin in ["0000", "0000", "1234"]:
            old.enter_pin(pin)
        old.lock()
        eq("blocked", old.enter_pin("0000"))
        door = SmartLock()
        for pin in ["0000", "0000", "1234"]:
            door.enter_pin(pin)
        door.lock()
        eq("wrong pin, tries left: 2", door.enter_pin("0000"))
    check("5. a new day starts a new count (today's lock blocks the door)", False, t5)

    def t6():
        eq(["wrong pin, tries left: 2", "wrong pin, tries left: 1", "unlocked"],
           try_pins(SmartLock(), ["1111", "2222", "1234"]))
    check("6. stretch: try_pins", True, t6)
    summary()


if __name__ == "__main__":
    run()
