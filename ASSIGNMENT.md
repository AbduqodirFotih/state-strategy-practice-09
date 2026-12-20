# Practice 9: State and Strategy, all easy

Six short tasks, three for each pattern. Each one takes about 10 minutes.

## Before you start

```
node --version     # 18 or newer, for JavaScript
java -version      # 11 or newer, for Java
python3 --version  # 3.8 or newer, for Python (on Windows: python --version)
```

Pick ONE language for the whole class: JavaScript, Java or Python. All three versions have the same tasks
and the same checks.

## How every task works

- JavaScript: one folder per task. You edit one file (named below); `*.test.js` holds the checks.
  Run: `node --test <name>.test.js`
- Java: one file per task with everything in it. Run: `java ST1Light.java` (and so on).
- Python: one file per task with everything in it. Run: `python3 st1_light.py` (on Windows: `python st1_light.py`).
  Python names use snake_case: `canGo` is `can_go`, `enterPin` is `enter_pin`, and so on.
- Read TODAY'S CODE first. It works, but it has the problem the pattern fixes.
- Edit only the YOUR CODE parts. The checks are the spec: don't change them.
- At the start every check fails with a TODO message. You're done when every check passes.
  Stretch checks show SKIP until you do them.
- Work in pairs: one types, one reads the checks. Swap at every TODO.

## The two patterns in one line each

- **State:** an object whose behaviour depends on its stage keeps a state object, one class per stage, and
  passes every call to it. Each state class knows its own rules and switches the object to the NEXT state
  itself.
- **Strategy:** a job that can be done in several ways gets one class (or one function) per way, all with
  the same method. The object that does the job holds one strategy, and the CLIENT chooses or swaps it.

## State

### ST1 · Traffic light (10 min)
`js/st1-light/light.js`, `java/ST1Light.java` or `python/st1_light.py`

Today the rules for each colour are spread over several functions. `Green` is given as an example state.

- TODO 1: `Yellow`: can't go; red comes next.
- TODO 2: `Red`: can't go; green comes next.
- TODO 3: `TrafficLight.canGo()` and `change()` pass the work on to the current state.
- Stretch: `Blinking`, night mode.

### ST2 · An order's status (10 min)
`js/st2-order/order.js`, `java/ST2Order.java` or `python/st2_order.py`

Today every action checks the status with its own chain of `if`s, and one case gives a wrong message.
`Order` (the context) and `NewOrder` are given.

- TODO 1: `PaidOrder`: pay, ship, cancel.
- TODO 2: `ShippedOrder`.
- TODO 3: `CancelledOrder`.
- Stretch: `DeliveredOrder`, a new state that needs no change anywhere else.

### ST3 · A smart door lock (10 min)
`js/st3-lock/lock.js`, `java/ST3Lock.java` or `python/st3_lock.py`

Three wrong PINs block the door. Today the wrong-PIN counter is never reset, so two typos on Monday and one
on Friday block it. `SmartLock` and `Unlocked` are given.

- TODO 1: `Locked.enterPin`: the right PIN opens; wrong PINs count down; the 3rd blocks.
- TODO 2: `Locked.lock`.
- TODO 3: `Blocked`.
- Stretch: `tryPins(door, pins)`.

## Strategy

### SG1 · Delivery price (10 min)
`js/sg1-delivery/delivery.js`, `java/SG1Delivery.java` or `python/sg1_delivery.py`

Today every delivery method is an `if` in one function. `Courier` is given as an example strategy.

- TODO 1: `Pickup`: free.
- TODO 2: `Express`: 25 000 + 2 000 per km.
- TODO 3: `Checkout.total(sum, km)` uses the chosen strategy.
- Stretch: `cheapest(options, km)`.

### SG2 · Grading scales (10 min)
`js/sg2-grades/grades.js`, `java/SG2Grades.java` or `python/sg2_grades.py`

Today every university's scale is a block of `if`s in one function. `FiveScale` is given as an example.

- TODO 1: `LetterScale`: A to F.
- TODO 2: `PassFail`.
- TODO 3: `Gradebook.gradeAll(scores)` uses the chosen scale.
- Stretch: `count(scores, grade)`.

### SG3 · Search modes (10 min)
`js/sg3-search/search.js`, `java/SG3Search.java` or `python/sg3_search.py`

This time a strategy is just a FUNCTION, like the one you give to `array.filter` or a Java `Comparator`.
`exact` is given as an example.

- TODO 1: `startsWith`.
- TODO 2: `contains`.
- TODO 3: `search(items, query, match)`.
- Stretch: `ignoreCase(match)`, a function that returns a new strategy.

## When you finish

Fill in `answers.txt` and send it to your teacher. Unfinished tasks and the stretches are homework.
