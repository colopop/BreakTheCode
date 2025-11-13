from tile import Tile
from card import Question
import itertools

question_deck = set([

#sum of left
Question(
	"left sum",
	"What is the sum of your 3 leftmost tiles?",
	lambda tiles: sum(t.value() for t in tiles[2:]),
	range(1, 24)
	),

#sum of middle
Question(
	"middle sum",
	"What is the sum of your central tiles?",
	lambda tiles: sum(t.value() for t in tiles[1:4]) if len(tiles) == 5 else sum(t.value() for t in tiles[1:3]),
	range(2, 26)
	),

#sum of right
Question(
	"right sum",
	"What is the sum of your 3 rightmost tiles?",
	lambda tiles: sum(t.value() for t in tiles[-3:]),
	range(4, 27)
	),

#sum of white
Question(
	"white sum",
	"What is the sum of your white tiles?",
	lambda tiles: sum(t.value() for t in tiles if t.color() == "w"),
	range(36)
	),

#sum of black
Question(
	"black sum",
	"What is the sum of your black tiles?",
	lambda tiles: sum(t.value() for t in tiles if t.color() == "b"),
	range(36)
	),

#total sum
Question(
	"sum",
	"What is the sum of your tiles?",
	lambda tiles: sum(t.value() for t in tiles),
	range(4,42)
	),

#max-min
Question(
	"high low",
	"What is the difference between your highest and lowest tiles?",
	lambda tiles: tiles[-1].value() - tiles[0].value(),
	range(2,9)
	),

#number of white
Question(
	"white count",
	"How many white tiles do you have?",
	lambda tiles: sum((1 for t in tiles if t.color() == "w")),
	range(6)
	),

#number of black
Question(
	"black count",
	"How many black tiles do you have?",
	lambda tiles: sum((1 for t in tiles if t.color() == "b")),
	range(6)
	),

#number of odd
Question(
	"odd count",
	"How many odd tiles do you have?",
	lambda tiles: sum(t.value() % 2 for t in tiles),
	range(6)
	),

#even count
Question(
	"even count",
	"How many even tiles do you have?",
	lambda tiles: sum(1 - t.value() % 2 for t in tiles),
	range(6)
	),

#0 location
Question(
	"zero",
	"Where are your #0 tiles?",
	lambda tiles, num: tuple(i for i,t in enumerate(tiles) if t.value() == 0),
	[tuple(), (0,), (1,), (0,1)]
	),

#1/2 location
Question(
	"one two",
	"Where are your #1/#2 tiles?",
	lambda tiles, num: tuple(i for i,t in enumerate(tiles) if t.value() == num),
	[tuple(), (0,), (1,), (2,), (3,), (4,)] + list(itertools.pairwise(range(5))),
	(1, 2)
	),

#3/4 location
Question(
	"three four",
	"Where are your #3/#4 tiles?",
	lambda tiles, num: tuple(i for i,t in enumerate(tiles) if t.value() == num),
	[tuple(), (0,), (1,), (2,), (3,), (4,)] + list(itertools.pairwise(range(5))),
	(3, 4)
	),

#5 location
Question(
	"five",
	"Where are your #5 tiles?",
	lambda tiles, num: tuple(i for i,t in enumerate(tiles) if t.value() == 5),
	[tuple(), (0,), (1,), (2,), (3,), (4,)] + list(itertools.pairwise(range(5)))
	),

#6/7 location
Question(
	"six seven",
	"Where are your #6/#7 tiles?",
	lambda tiles, num: tuple(i for i,t in enumerate(tiles) if t.value() == num),
	[tuple(), (0,), (1,), (2,), (3,), (4,)] + list(itertools.pairwise(range(5))),
	(6, 7)
	),

#8/9 location
Question(
	"eight nine",
	"Where are your #8/#9 tiles?",
	lambda tiles, num: tuple(i for i,t in enumerate(tiles) if t.value() == num),
	[tuple(), (1,), (2,), (3,), (4,)] + list(itertools.pairwise(range(1,5))),
	(8, 9)
	),

#number of duplicates
Question(
	"duplicates",
	"How many of your tiles have the same number?",
	lambda tiles: tuple(1 for i, t in enumerate(tiles[:-1]) if t.value() == tiles[i+1].value()),
	[0, 1, 2]
	),

#consecutive
Question(
	"consecutive",
	"Which neighboring tiles are consecutive?",
	lambda tiles: tuple((i, i+1) for i, t in enumerate(tiles[:-1]) if t.value() + 1 == tiles[i+1].value()),
	[tuple()] + 
	list(tuple(itertools.pairwise(range(5)))) + 
	list(tuple(itertools.combinations(itertools.pairwise(range(5)), 2))) + 
	list(tuple(itertools.combinations(itertools.pairwise(range(5)), 3))) + 
	list(tuple(itertools.combinations(itertools.pairwise(range(5)), 4)))
	),

#neighboring same color
Question(
	"color neighbors",
	"Which neighboring tiles have the same color?",
	lambda tiles: tuple((i, i+1) for i, t in enumerate(tiles[:-1]) if t.color() == tiles[i+1].color()),
	[tuple()] + 
	list(tuple(itertools.pairwise(range(5)))) + 
	list(tuple(itertools.combinations(itertools.pairwise(range(5)), 2))) + 
	list(tuple(itertools.combinations(itertools.pairwise(range(5)), 3))) + 
	list(tuple(itertools.combinations(itertools.pairwise(range(5)), 4)))
	),

#c>4
Question(
	"c>4",
	"Is your third tile greater than 4?",
	lambda tiles: tiles[2] > 4,
	[True, False]
	)
])

tile_deck = set([Tile(x, 'w') for x in range(5)] +
            [Tile(x, 'b') for x in range(5)] +
            [Tile(x, 'w') for x in range(6,10)] + 
            [Tile(x, 'b') for x in range(6,10)] + 
            [Tile(5, 'g'), Tile(5, 'g')])


def GetQuestionDeck():
	return question_deck[:]

def GetAllTiles():
	return tile_deck.copy()

def GetQuestionsAsDict():
	return {q.id : q for q in question_deck}