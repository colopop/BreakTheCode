from tile import Tile
from card import Question
import deck
import itertools
from typing import *

class Player(object):

	def __init__(self, name: str):
		self._id = name
		self._tiles = (,)

	def deal_tiles(self, tiles: Tuple[Tile], opponents: Tuple[Player]) -> None:
		self._tiles = tiles
		self._opponents = opponents
		#create the possibility space. 
		#there should be about 3000 options in a 2p-3p game and 1800 in a 4p game.
		unowned_tiles = set(t for t in deck.GetAllTiles() if t not in tiles)
		self.solution_space = set()
		for tileset in itertools.combinations(unowned_tiles, 5):
			self.solution_space.add(tuple(sorted(tileset)))
		self.opponent_space = {opponent._id: solution_space.copy() for opponent in opponents}

	def move(self, questions: List[Question]) -> int: 
		pass

	def ask(self, question: Question, args=None:Optional[int]) -> Any:
		return question.ask(self._tiles, args)

	def update(self, question: Question, answer: Any opponent: Player) -> None:
		#only include tilesets that correctly answer the question
		self.opponent_space[opponent._id] = set(tileset for tileset in self.solution_space[opponent._id] if question.ask(tiles, args) == answer)

		#in 3p+, check for deductions that can be made about the other opponents
		#in particular, find tiles that MUST belong to this opponent and remove them from other opponents
		sample = next(iter(self.opponent_space[opponent._id]))
		for tile in sample:
			if len(t for t in self.opponent_space[opponent._id] if tile not in t) == 0:
				for o in self.opponent_space:
					if o._id != opponent._id:
						self.opponent_space[o._id] = set(t for t in self.opponent_space[o._id] if tile not in t)
				if len(self.opponent_space) > 1:
					self.solution_space = (t for t in self.solution_space if tile not in t)
				else:
					self.solution_space = self.opponent_space[opponent._id]


#picks the option which divides the search space most evenly at the current step.
#no looking ahead more than one step at a time.
class GreedyPlayer(Player):		

	def move(self, questions: List[Question]) -> Tuple[int, Optional[int]]:

		#ONLY works for 2 players right now!!!
		#TODO: make it work for 3+. this will be much more involved.
		data = []
		averages = {}
		for q in question:
			data.append([])
			if q.num_arguments() == 0:
				data[-1].append([0,0])
			else:
				data[-1].extend([0,0] for _ in range(q.num_arguments()))
			for ans in q.codomain:
				if q.num_arguments() == 0:
					subset = filter(lambda t: q.ask(t) == ans, self.solution_space)
					data[-1][0][0] += len(subset)
					data[-1][0][1] += 1 if len(subset) > 0 else 0
				else:
					for arg in range(q.num_arguments()):
						subset = filter(lambda t: q.ask(t, arg) == ans, self.solution_space)
						data[-1][arg][0] += len(subset)
						data[-1][arg][1] += 1 if len(subset) > 0 else 0
			if q.num_arguments() == 0:
				averages[(len(data)-1, None)] = data[-1][0][0]/data[-1][0][1]
			else:
				for arg in range(q.num_arguments()):
					averages[(len(data)-1, arg)] = data[-1][arg][0]/data[-1][arg][1]

		return min(averages, key=lambda x: averages[x])