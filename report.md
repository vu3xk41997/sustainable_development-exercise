# My view on clean code: *a title of your own*

<!--
The template for your report in Assignment 3: copy it to report.md in the root of your repo and write there, never
in this file. Keep the headings. Replace each comment with your text.

You write the report as you go: most exercises end with a step "Your findings on ..." that tells you which chapter
to add a few lines to. Bullets are fine while you work; rewrite them into prose before you hand in.

Every claim about your own work needs evidence that only you have: a commit (its SHA, linked), a line of code, a
number you measured, a mistake you made. A general definition without an example of your own does not count.

doc/writing-the-report.md explains what each part should contain, and how it is graded.
-->

- **Name:** Mei-Yu Chen
- **Email:** mei-yu.chen0005@stud.hkr.se
- **Education program:** Bachelor Programme in Software Development (TBSE3)
- **Group in Assignment 2:** Group 8 [(GitHub Repo)](https://github.com/vu3xk41997/sustainable_development-yatzy)
- **Video:** *link to your video, 5 to 7 minutes*

## 1 What I think clean code is, version 1

<!--
Replace this comment with one to three paragraphs: what makes code easy or hard to read, test and change, in your
own words, from the code you have met so far.

Written at the end of exercise 03, before the course has said much about clean code, and committed then. Do not
change the text afterwards: chapter 11 compares with it, and the commit shows when it was written.
-->
Clean code means the code is structured and easy to understand, a block of code with only one purpose is clean code to me. It should be easy to test and debug, since we can only test one thing at a time, keeping the code simple and small makes testing easier. 

Having clean code also means having meaningful, modular, and reusable code. I prefer to have a small function that can be used repeatedly than writing similar block of code in different methods. This lowers the chance of having typo or small mistakes in the repetative code.

## 2 The project and its tools

<!--
How a Python project is set up in the course, and the tools that keep it in order: uv, poe, ruff, pytest, coverage.
Which helped you, which got in your way, and which would you keep in your next project?
-->
- uv
- poe
- ruff
- tests
- Markdown

### What I did

### An open question

### What I think now

## 3 Unit tests

<!-- Writing tests: what to test, arrange-act-assert, fixtures, parametrize, coverage and what it does not show. -->

### What I did
First I went through [`game.py`](src/pig/game.py) and wrote down a list of potential tests. When writing the tests, I started with the game setup, including first player, starting scores, default goal, etc.

Next, I created `FakeDie` class to control the value of each roll, it was more predictable to test the game mechanism using the fake die than relying on chance. Later, I use `parametrize` to test multiple cases at once, as well as testing errors.

Finally, I double checked the list I created in the beginning and coverage report to make sure that all the potential tests are done. In the end, I tested an edge case with exact score as the goal and found a bug, which I fixed.

Check list of potential tests:
```python
"""
To test:
[X] Is there at least 2 players?
[X] Does each player has unique name?
[X] Is goal at least 1?
[X] Does all players start at 0 points?
[X] Turn total increase when roll at least 2
[X] Turn ends when player roll a 1, turn total set to 0 and it's next player's turn
[X] Turn ends when player hold, turn total is added to player score and it's next player's turn
[X] If score is more than (including) goal when player hold, the player wins
"""
```

### An open question
How detail does the tests have to be? Does more tests means better code?

### What I think now
Coverage report is a tool to help checking if all lines are tested. However, reaching 100% on coverage report doesn't necessary mean all cases are tested, some corner cases needs to be checked manually. Thus, it's important to go through the code in the beginning to try to think of all cases and double check them in the end to make sure all corner cases are covered.

## 4 TDD

<!-- Test-driven development: red, green, refactor, and what it did to your code and the way you worked. -->

### What I did
In this exercise, I started with [`test_computer.py`](tests/pig/test_computer.py) to set up tests, then write code in [`computer.py`](src/pig/computer.py) that pass the tests. Since there are two mechanism in the Pig game, hold as strategy and play a turn. Seperating them in the test is an easier approach. First part of the tests focus on `HoldAt()` strategy and second part focus on `play_turn()`.

Each test can have up to 3 commits, red, green, and refactor. Starting with setting up test case skeloton and expect it to fail (red), write code in actual method to pass the test (green), finally refactor test or method if needed.

Finally, set up a tournament in [`tournament.py`](src/pig/tournament.py) for multiple games between 2 computer with different `HoldAt()` limit.

![Commit records for TDD exercise](img/tdd_commit.png)
*Figure 1. The commit records for TDD exercise. Including 3 kinds of commit: red, green, and refactor.*

### An open question
I use `parametrize` in many tests, sometimes I'm not sure if a test case is necessary and meaningful to have. I want to have more coverage than missing edge cases. How do I find the balance for testing?

### What I think now
Writing tests from scratch without existing mechanism/methods can be intimidating. Listing out rules and test cases, dividing responsibility, starting with small and simple can make it easier to progress. Taking it step by step and make sure new implementation doesn't break existing code can ensure good progress.

## 5 Code that is hard to test

<!--
Code that was not written to be tested: what made it hard (input, output, randomness, time, globals),
characterisation tests, seams, test doubles and monkeypatch.
-->

### What I did

### An open question

### What I think now

## 6 Clean code

<!-- Names, functions, structure, smells and refactorings: the code you made cleaner, and the rules you broke. -->

### What I did

### An open question

### What I think now

## 7 Metrics

<!-- The numbers from ruff, radon, complexipy and coverage: what they showed, and what they did not. -->

### What I did

### An open question

### What I think now

## 8 Teamwork in Assignment 2

<!--
What you saw of your own and your group's work: what was hard or a challenge, in the code and between you, and a
part of your own work you are pleased with. From your diary and the group's history.
-->

## 9 My own refactoring

<!--
A small refactoring of your own, in this repo: the code before, the tests you put around it first, the steps, and
the code after, measured before and after. Link the commits, and the tags before and after.
-->

## 10 The whole quiz

<!--
For grade 4 and 5: the rest of the quiz after chapter 9, under test and refactored, both bugs fixed test first,
measured before and after. If you aim for grade 3, write "Not done." here.
-->

## 11 What I think clean code is, version 2

<!--
Written last. What you think clean code is now, set next to version 1: what changed, what did not, and why. Point to
the chapters that changed your mind.
-->

## 12 References

<!-- The sources you refer to in the text: at least one from the course and one from outside it. -->
