from tile import Tile
from card import Question 
import deck
import itertools
from typing import *


def possibilities(known_tiles: List[Tile], questions: Tuple[Question, Optional[int], Any]) -> None:
	unowned_tiles = set(t for t in deck.GetAllTiles() if t not in known_tiles)
	solution_space = set()
	for tileset in itertools.combinations(unowned_tiles, 5):
		solution_space.add(tuple(sorted(tileset)))
	for q in questions:
		solution_space = list(filter(lambda t: q[0].ask(t, q[1]) == q[2], solution_space))
	return solution_space