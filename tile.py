from typing import *
from termcolor import * 

print_color = {
	'w': "white",
	'b': "dark_grey",
	'g': "green"
	}

class Tile(object):

	def __init__(self, value: int, color: str):
		assert(value >= 0 and value <= 9)
		assert(color == "w" or color == "b" or color == "g")
		assert((value == 5 and color == "g") or (value != 5 and color != "g"))

		self._value = value
		self._color = color

	def __eq__(self, other):
		return self._value == other._value and self._color == other._color

	def __lt__(self, other):
		return self._value < other._value if self._value != other._value else self._color == 'b'

	def __hash__(self):
		return hash((self._value, self._color))

	def __repr__(self):
		return colored(str(self._value), print_color[self._color])

	def value(self): return self._value
	def color(self): return self._color

