"""Tests for pig.computer: a computer player for Pig, built test first."""

import pytest

from pig.computer import HoldAt, play_turn
from pig.game import PigGame

"""
To test:

HoldAt
[X] 1. HoldAt(20) rolls when the turn total is 0
[X] 2. HoldAt(20) holds when the turn total is 20
[X] 3. HoldAt(20) rolls when the turn total is 19, and holds at 25
[X] 4. the limit is 20 by default
[X] 5. the limit can be chosen: HoldAt(10) holds at 10
[X] 6. holds below the limit when holding wins the game: score 95, turn total 5, goal 100
[X] 7. rolls when holding is one short of winning: score 95, turn total 4

play_turn
[X] 8. rolls until the strategy holds, then holds: dice 6, 6, 6, 4 give 22, and it is Betty's turn
[X] 9. stops on a 1: dice 5, 1 give a score of 0, and it is Betty's turn
[X] 10. returns the values it rolled: dice 6, 6, 6, 4 return [6, 6, 6, 4]
[X] 11. can win the game: score 95, a 6, and Adam has won
[X] 12. two computer players play a whole game to the end
"""


@pytest.fixture
def game():
    """A two-player game with the default goal of 100."""
    return PigGame(["Adam", "Betty"])


# @pytest.mark.xfail(strict=True, reason="HoldAt does not decide yet")
def test_hold_at_20_rolls_when_the_turn_total_is_0(game):
    strategy = HoldAt(20)

    assert strategy.wants_to_roll(game)


# @pytest.mark.xfail(strict=True, reason="HoldAt does not hold at limit yet")
def test_hold_at_20_holds_when_the_turn_total_is_20(game):
    strategy = HoldAt(20)

    game.turn_total = 20

    assert not strategy.wants_to_roll(game)


@pytest.mark.parametrize(("value", "result"), [(19, True), (25, False)])
def test_hold_at_20_rolls_when_the_turn_total_is_below_limit_and_holds_above_limit(
    game, value, result
):
    strategy = HoldAt(20)

    game.turn_total = value

    assert strategy.wants_to_roll(game) == result


# @pytest.mark.xfail(strict=True, reason="default limit is not set yet")
def test_limit_is_20_by_default():
    strategy = HoldAt()

    assert strategy.limit == 20


@pytest.mark.parametrize("value", [10, 15, 25, 30])
def test_holds_at_chosen_limit(game, value):
    strategy = HoldAt(value)

    game.turn_total = value

    assert not strategy.wants_to_roll(game)


# @pytest.mark.xfail(strict=True, reason="hold limit not set yet")
def test_holds_below_the_limit_when_holding_wins(game):
    strategy = HoldAt()

    game.scores[game.player] = 95
    game.turn_total = 5

    assert not strategy.wants_to_roll(game)


@pytest.mark.parametrize(["score", "turn"], [(95, 4), (94, 5), (93, 6), (96, 3), (97, 2)])
def test_rolls_when_holding_is_one_short_of_winning(game, score, turn):
    strategy = HoldAt()

    game.scores[game.player] = score
    game.turn_total = turn

    assert strategy.wants_to_roll(game)


# @pytest.mark.xfail(strict=True, reason="play_turn does not play yet")
@pytest.mark.parametrize(
    ("dice", "score"),
    [
        ([6, 6, 6, 4], 22),
        ([2, 3, 4, 5, 6, 2], 20),
        ([6, 5, 6, 5, 6], 22),
    ],
)
def test_play_turn_rolls_until_the_limit_then_holds(game, fake_die, dice, score):
    game.die = fake_die(*dice)

    play_turn(game, HoldAt(20))

    assert game.scores["Adam"] == score
    assert game.player == "Betty"


# @pytest.mark.xfail(strict=True, reason="stop limit not set yet")
@pytest.mark.parametrize(
    ["dice", "score"],
    [
        ([5, 1], 0),
        ([3, 4, 1], 0),
        ([5, 6, 1, 2], 0),
    ],
)
def test_play_turn_stops_on_1(game, fake_die, dice, score):
    game.die = fake_die(*dice)

    play_turn(game, HoldAt(20))

    assert game.scores["Adam"] == score
    assert game.player == "Betty"


# @pytest.mark.xfail(strict=True, reason="rolled values not saved")
@pytest.mark.parametrize(
    ("dice", "expected"),
    [
        ([6, 6, 6, 4], [6, 6, 6, 4]),
        ([5, 4, 3, 1, 2], [5, 4, 3, 1]),
        ([5, 6, 5, 6, 5], [5, 6, 5, 6]),
    ],
)
def test_play_turn_returns_the_values_it_rolled(game, fake_die, dice, expected):
    game.die = fake_die(*dice)

    rolled_values = play_turn(game, HoldAt(20))

    assert rolled_values == expected


@pytest.mark.parametrize(["score", "turn"], [(95, 6), (96, 4), (97, 4)])
def test_play_turn_can_win_the_game(game, fake_die, score, turn):
    game.die = fake_die(turn)
    game.scores[game.player] = score

    play_turn(game, HoldAt(20))

    assert game.winner == "Adam"


def test_a_game_between_two_computer_players_ends():
    game = PigGame(["Adam", "Betty"])
    players = {"Adam": HoldAt(20), "Betty": HoldAt(25)}

    while not game.is_over():
        play_turn(game, players[game.player])

    assert game.scores[game.winner] >= 100
