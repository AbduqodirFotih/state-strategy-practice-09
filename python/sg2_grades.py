# SG2 · Strategy · easy: grading scales (Python)
# Run: python3 sg2_grades.py        (Python 3.8 or newer, nothing to install)
# Edit only the YOUR CODE parts. Run again until every line says PASS.


# ======================= TODAY'S CODE (works, but look at it) ===========
# Every university's scale is a block of ifs in one function. A partner
# university with a new scale means editing it again.
def grade_legacy(score, system):
    if system == "five":
        if score >= 86:
            return "5"
        if score >= 71:
            return "4"
        if score >= 56:
            return "3"
        return "2"
    if system == "letter":
        if score >= 90:
            return "A"
        if score >= 80:
            return "B"
        if score >= 70:
            return "C"
        if score >= 60:
            return "D"
        return "F"
    if system == "passfail":
        return "pass" if score >= 56 else "fail"
    raise ValueError("unknown system: " + system)


# ======================= YOUR CODE ======================================
# Every scale has grade(score), for a score from 0 to 100.
class FiveScale:
    """An example strategy (given): the 5-point scale."""

    def grade(self, score):
        if score >= 86:
            return "5"
        if score >= 71:
            return "4"
        if score >= 56:
            return "3"
        return "2"


class LetterScale:
    """90+ "A", 80+ "B", 70+ "C", 60+ "D", below that "F"."""

    def grade(self, score):
        # TODO 1: 90+ "A", 80+ "B", 70+ "C", 60+ "D", otherwise "F" (copy FiveScale's shape).
        if score >= 90:
            return "A"
        if score >= 80:
            return "B"
        if score >= 70:
            return "C"
        if score >= 60:
            return "D"
        return "F"


class PassFail:
    """56 or more: "pass"; below that: "fail"."""

    def grade(self, score):
        # TODO 2: 56 or more: "pass", otherwise "fail".
        return "pass" if score >= 56 else "fail"


class Gradebook:
    """The context: it holds ONE scale and uses it."""

    def __init__(self, scale):  # given
        self.scale = scale

    def set_scale(self, scale):  # given
        self.scale = scale

    def grade_all(self, scores):
        """The grade of every score, in the same order."""
        # TODO 3: self.scale.grade(s) for every score, in a list.
        return [self.scale.grade(score) for score in scores]

    def count(self, scores, grade):
        """STRETCH: how many of the scores get this grade with the current scale."""
        # STRETCH: count the scores whose grade with self.scale equals grade.
        return sum(1 for score in scores if self.scale.grade(score) == grade)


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


SCORES = [92, 75, 60, 40]


def run():
    def t1():
        s = LetterScale()
        eq(["A", "A", "B", "B", "C", "D", "F"], [s.grade(x) for x in [95, 90, 89, 80, 70, 60, 59]])
    check("1. LetterScale, at every border", False, t1)

    def t2():
        eq("pass", PassFail().grade(56))
        eq("fail", PassFail().grade(55))
    check("2. PassFail: 56 is a pass", False, t2)

    def t3():
        eq(["5", "4", "3", "2"], Gradebook(FiveScale()).grade_all(SCORES))
    check("3. the gradebook uses its scale", False, t3)

    def t4():
        book = Gradebook(FiveScale())
        book.set_scale(LetterScale())
        eq(["A", "C", "D", "F"], book.grade_all(SCORES))
        book.set_scale(PassFail())
        eq(["pass", "pass", "pass", "fail"], book.grade_all(SCORES))
    check("4. switch the scale: the same scores, other grades", False, t4)

    def t5():
        scales = {"five": FiveScale(), "letter": LetterScale(), "passfail": PassFail()}
        for system, scale in scales.items():
            for score in range(101):
                eq(grade_legacy(score, system), scale.grade(score))
    check("5. the same grades as today's code, for every score 0 to 100", False, t5)

    def t6():
        book = Gradebook(FiveScale())
        eq(2, book.count([92, 75, 60, 40, 88], "5"))
        book.set_scale(PassFail())
        eq(1, book.count([92, 75, 60, 40, 88], "fail"))
    check("6. stretch: count", True, t6)
    summary()


if __name__ == "__main__":
    run()
