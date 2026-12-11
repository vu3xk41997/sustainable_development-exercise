# The dice example

## What it does
The program rolls 5 dice every time it runs. It displays the values of each die and the sum of the values.
- [`dice.py`](src/dice/dice.py)
    - `Die` class: Configure a dice with 6 sides by default
        - `__init__()`: Initiate the class, default is 6 sides with minimum 2 sides, die value is randomly selected
        - `roll()`: Decide the die value, ranging from 1 to amount of sides on the die
    - `Hand` class: Configure a hand that rolls 5 dice by default
        - `__init__()`: Initiate the hand, default is 5 dice
        - `roll()`: Roll all dice and return each of their value
        - `total()`: Return sum of all values, return 0 if no die
- [`__main__.py`](src/dice/__main__.py)
    - `main()`: Create a hand object and roll dice, then print dice values and total value

## The code
Following example shows how the value of a die is decided. By default, a die has 6 sides and use`random.Random` as random number generator. The method first check if the die has at least 2 sides, and the value is generated with `random.Random` or optional random number generator, `random.Random()` instance is created if optional one doesn't work. The initial value of the die is set to `None`, meaning it hasn't been rolled yet.
``` python
class Die:
    def __init__(self, sides: int = 6, rng: random.Random | None = None) -> None:
        if sides < 2:
            raise ValueError(f"a die needs at least 2 sides, got {sides}")
        self.sides = sides
        self._rng = rng or random.Random()
        self.value: int | None = None
```
Since each die value is generated randomly which is unpredictable and difficult to test. Having `FixedRandom` class in tests allows controlled dice results or even test specific combination and checks the game behaviour correctly without relying on real randomness. 

## Measurements
|Method|Cyclomatic Complexity|Cognitive Complexity|
|------|--------------------:|-------------------:|
|`Die.__init__()`|3|2|
|`Die.roll()`|1|0|
|`Hand.__init__()`|3|1|
|`Hand.roll()`|2|0|
|`Hand.total()`|3|1|

Above data retrieved using `$uv run poe metrics` in terminal. Lower scores means the method is more simple and easier to understand, while higher scores means more complex method and potentially harder to test and maintain.

## Test coverage
![Coverage report for the dice package, every line is run by a test](img/coverage.png)
*Figure 1. The coverage report for `dice.py`. Green line means the line of code is tested. Image shows that all lines are tested.*

## Diagrams
### Class Diagram
```mermaid
classDiagram
    Hand *-- "1...*" Die: contains
    class Die {
        +int sides
        +int? value
        -Ramdon _rng
        +__init__(sides, rng)
        +roll() int
    }
    class Hand {
        +list~Die~ dice
        +__init__(count, rng)
        +roll() list~int~
        +total() int
    }
```
### Flowchart
```mermaid
flowchart TD
  A[Run Main] --> B[Create a hand with 5 dice]
  B --> C[Create each die with 6 sides]
  C --> D{Sides < 2?}
  D -- yes --> E[Raise ValueError and stop]
  D -- no --> F[Initialize die]
  F --> G[Roll each die with value between 1 and 6]
  G --> H[Return a list of dice values]
  H --> I[Calculate total value]
  I --> J[Print dice values and total value]
```