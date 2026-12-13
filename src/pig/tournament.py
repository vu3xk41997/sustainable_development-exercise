"""Let two computer players play many games of Pig, and count the wins."""

from pig.computer import HoldAt, play_turn
from pig.game import PigGame

GAMES = 1000
# LIMITS = (10, 15)  # -> result: {10: 342, 15: 658}
LIMITS = (20, 25)  # -> result: {20: 491, 25: 509}
# LIMITS = (30, 50)  # -> result: {30: 660, 50: 340}
# LIMITS = (40, 60)  # -> result: {40: 587, 60: 413}


def main() -> None:
    wins = {limit: 0 for limit in LIMITS}
    for n in range(GAMES):
        limits = LIMITS if n % 2 == 0 else LIMITS[::-1]
        players = {f"hold at {limit}": HoldAt(limit) for limit in limits}
        game = PigGame(list(players))
        while not game.is_over():
            play_turn(game, players[game.player])
        wins[players[game.winner].limit] += 1
    print(wins)


if __name__ == "__main__":
    main()
