from datetime import datetime

from business_object.game import Game, Game_mode_enum
from business_object.game_mode import CoinFlipMode, DiceMode
from business_object.game_mode_factory import GameModeFactory
from business_object.player import Player
from business_object.scoring_strategy import ScoringStrategy

p1 = Player(username="test1", elo=0, email="")
p2 = Player(username="test2", elo=0, email="")

# 2.1
test_game = Game(
    p1=p1,
    p2=p2,
    winner=None,
    game_mode=Game_mode_enum.COINFLIP,
    description="un resultat test",
    timestamp=datetime.now(),
)

print(test_game)

# 2.2
print("-" * 10)
mode = DiceMode()
g = mode.play(p1, p2)
print(g)
print(g.description)
print("")
mode = CoinFlipMode()
g = mode.play(p1, p2, "heads")
print(g)
print(g.description)

# 2.3
print("-" * 10)
game_mode = GameModeFactory.get_mode(Game_mode_enum.COINFLIP)
game = game_mode.play(p1, p2, "heads")
print(game)
print(game.description)
print("")
game_mode = GameModeFactory.get_mode(Game_mode_enum.DICE)
game = game_mode.play(p1, p2)
print(game)
print(game.description)

# 2.4
score = ScoringStrategy()
print(p1)
print(p2)
score.update_player_ratings(game)
print(p1)
print(p2)
