"""Computer players for Pig."""

from pig.game import PigGame


class HoldAt:
    """A computer strategy that rolls until it reaches a chosen turn total.

    The strategy also holds if doing so will win the game.
    """

    def __init__(self, limit=20) -> None:
        """Create a strategy with a chosen turn total limit"""
        self.limit = limit

    def wants_to_roll(self, game: PigGame) -> bool:
        """Return True if computer should roll, otherwise False"""
        reached_limit = game.turn_total >= self.limit
        holding_wins = game.scores[game.player] + game.turn_total >= game.goal
        return not (reached_limit or holding_wins)


def play_turn(game: PigGame, strategy: HoldAt) -> list[int]:
    rolled_values = []
    while strategy.wants_to_roll(game):
        value = game.roll()
        rolled_values.append(value)
        if value == 1:
            return rolled_values
    game.hold()
    return rolled_values
