from tile import Tile
from typing import *

class Question(object):

	def __init__(self, 
		name: str, 
		description: str, 
		rule: Callable[[Tuple[Tile], Optional[int]], Any],
		codomain: Any,
		extra_args: Tuple[int]=tuple()
		):
		self.id = name
		self._description = description
		self._rule = rule
		self._args = extra_args #for cards that are really multiple questions like 1/2 or 6/7

	def ask(self, tiles: Tuple[Tile], extra_arg=None) -> Union[int|bool|Tuple[int]|Tuple[Tuple[int]]]:
		return self._rule(tiles) if extra_arg is None else self._rule(tiles, self._args[extra_arg])

	def num_arguments(self) -> bool:
		return len(self._args)

