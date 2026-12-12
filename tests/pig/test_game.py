import pytest

from pig.game import PigGame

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

""" Tests for pig.game. """


class FakeDie:
    """A stand-in for dice.Die whose rolls are given in advance."""

    def __init__(self, *values: int) -> None:
        self.values = list(values)

    def roll(self) -> int:
        return self.values.pop(0)


@pytest.fixture
def game():
    """A two-player game with a low goal, so that a few rolls can win it."""
    return PigGame(["Adam", "Betty"], goal=20)


def test_the_first_player_starts(game):
    assert game.player == "Adam"


def test_the_scores_start_at_zero(game):
    assert game.scores == {"Adam": 0, "Betty": 0}


def test_a_new_game_is_not_over(game):
    assert not game.is_over()


def test_the_goal_is_100_when_none_is_given():
    game = PigGame(["Adam", "Betty"])

    assert game.goal == 100


def test_a_hold_without_any_roll_passes_the_turn(game):
    game.hold()

    assert game.scores["Adam"] == 0
    assert game.player == "Betty"


@pytest.mark.parametrize("value", [2, 3, 4, 5, 6])
def test_a_roll_from_2_to_6_adds_to_the_turn_total(game, value):
    game.die = FakeDie(value)

    game.roll()

    assert game.turn_total == value


@pytest.mark.parametrize(
    ("rolls", "turn_total"),
    [
        ([4], 4),
        ([5, 3], 8),
        ([6, 6, 6], 18),
        ([2, 2, 2, 2, 2, 2], 12),  # many small rolls
    ],
)
def test_rolls_add_up_to_the_turn_total(game, rolls, turn_total):
    game.die = FakeDie(*rolls)

    for _ in rolls:
        game.roll()

    assert game.turn_total == turn_total


def test_a_1_loses_the_turn_total_and_passes_the_turn(game):
    game.die = FakeDie(4, 1)

    game.roll()
    game.roll()

    assert game.turn_total == 0
    assert game.player == "Betty"


def test_a_hold_adds_the_turn_total_to_the_score_and_passes_the_turn(game):
    game.die = FakeDie(4, 3)

    game.roll()
    game.roll()
    game.hold()

    assert game.scores["Adam"] == 7
    assert game.player == "Betty"


@pytest.mark.parametrize("count", [2, 3, 4])
def test_the_turn_goes_round_to_the_first_player_again(count):
    players = []
    for i in range(count):
        players.append(f"player{i}")
    game = PigGame(players)

    for _ in range(count):
        game.hold()

    assert game.player == players[0]


def test_pig_needs_at_least_two_players():
    with pytest.raises(ValueError, match="at least 2 players"):
        PigGame(["Adam"])


def test_pig_needs_at_least_two_players_also_with_none():
    with pytest.raises(ValueError, match="at least 2 players"):
        PigGame([])


def test_the_players_need_different_names():
    with pytest.raises(ValueError, match="different names"):
        PigGame(["Adam", "Adam"])


def test_the_goal_must_be_at_least_1():
    with pytest.raises(ValueError, match="at least 1"):
        PigGame(["Adam", "Betty"], goal=0)


def test_a_goal_of_1_is_allowed():
    game = PigGame(["Adam", "Betty"], goal=1)

    assert game.goal == 1


def test_a_score_exactly_at_the_goal_wins(game):
    game.die = FakeDie(6, 6, 4, 4)

    for _ in range(4):
        game.roll()
    game.hold()

    assert game.winner == "Adam"


def test_no_roll_after_the_game_is_over(game):
    game.die = FakeDie(6, 6, 6, 6)

    for _ in range(4):
        game.roll()
    game.hold()

    with pytest.raises(RuntimeError, match="game is over"):
        game.roll()


def test_no_hold_after_the_game_is_over(game):
    game.die = FakeDie(6, 6, 6, 6)

    for _ in range(4):
        game.roll()
    game.hold()

    with pytest.raises(RuntimeError, match="game is over"):
        game.hold()


@pytest.mark.parametrize(
    ("players", "goal", "message"),
    [
        (["Adam"], 100, "at least 2 players"),
        ([], 100, "at least 2 players"),
        (["Adam", "Adam"], 100, "different names"),
        (["Adam", "Betty"], 0, "at least 1"),
    ],
)
def test_a_new_game_that_cannot_be_created(players, goal, message):
    with pytest.raises(ValueError, match=message):
        PigGame(players, goal)
