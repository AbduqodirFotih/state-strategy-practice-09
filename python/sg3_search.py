# SG3 · Strategy · easy: search modes (a strategy can be just a function) (Python)
# Run: python3 sg3_search.py        (Python 3.8 or newer, nothing to install)
# Edit only the YOUR CODE parts. Run again until every line says PASS.


# ======================= TODAY'S CODE (works, but look at it) ===========
# The loop and the matching rules are mixed in one function. "Ignore case"
# or "ends with" means another if, and the mode is a string.
def search_legacy(items, query, mode):
    out = []
    for item in items:
        if mode == "exact":
            ok = item == query
        elif mode == "starts":
            ok = item.startswith(query)
        elif mode == "contains":
            ok = query in item
        else:
            raise ValueError("unknown mode: " + mode)
        if ok:
            out.append(item)
    return out


# ======================= YOUR CODE ======================================
# A match strategy is a FUNCTION: match(item, query) answers True or False.
# No class is needed: in Python a function is already an object you can pass
# around, just like sorted(items, key=len).
def exact(item, query):
    """An example strategy (given)."""
    return item == query


def starts_with(item, query):
    """Does the item start with the query?"""
    # TODO 1: item.startswith(query).
    return item.startswith(query)


def contains(item, query):
    """Is the query anywhere in the item?"""
    # TODO 2: query in item.
    return query in item


def search(items, query, match):
    """The context: keep the items for which match(item, query) is True."""
    # TODO 3: a list of the items for which match(item, query) is True.
    return [item for item in items if match(item, query)]


def ignore_case(match):
    """STRETCH: take a match strategy and return a NEW one that ignores upper
    and lower case: it lowercases both, then calls the strategy it was given."""
    # STRETCH: define and return a NEW function (item, query) that calls
    # match(item.lower(), query.lower()).
    def match_lower(item, query):
        return match(item.lower(), query.lower())
    return match_lower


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


CITIES = ["Tashkent", "Termiz", "Samarkand", "Bukhara", "Navoi", "Andijan"]


def run():
    def t1():
        eq(True, starts_with("Tashkent", "Tash"))
        eq(False, starts_with("Tashkent", "kent"))
    check("1. starts_with", False, t1)

    def t2():
        eq(True, contains("Samarkand", "ark"))
        eq(False, contains("Samarkand", "x"))
    check("2. contains", False, t2)

    def t3():
        eq(["Tashkent", "Termiz"], search(CITIES, "T", starts_with))
        eq(["Samarkand", "Andijan"], search(CITIES, "an", contains))
    check("3. search with a strategy", False, t3)

    def t4():
        def ends_with(item, query):
            return item.endswith(query)
        eq(["Bukhara"], search(CITIES, "a", ends_with))
    check("4. any function is a strategy: search doesn't change", False, t4)

    def t5():
        modes = {"exact": exact, "starts": starts_with, "contains": contains}
        for mode, match in modes.items():
            for q in ["Tashkent", "T", "an", "a"]:
                eq(search_legacy(CITIES, q, mode), search(CITIES, q, match))
    check("5. the same results as today's code", False, t5)

    def t6():
        eq(["Tashkent"], search(CITIES, "tash", ignore_case(starts_with)))
        eq(["Samarkand", "Andijan"], search(CITIES, "AN", ignore_case(contains)))
    check("6. stretch: ignore_case", True, t6)
    summary()


if __name__ == "__main__":
    run()
