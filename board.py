class Board:
	board_rows = 3
	board_columns = 3

	def __init__(self):
		self.turn = 0
		self.board_grid = [['-','-','-'],['-','-','-'],['-','-','-']]


	def print_board(self):
		for row in range(self.board_rows):
			for column in range(self.board_columns):
				print(f"{self.board_grid[row][column]}", end=" ")
			print(" ")

	# Check board for winners function
	# def check_board(self):

	
	def set_player_turn(self, player_turn):
		self.turn = player_turn
		return self.turn
		
