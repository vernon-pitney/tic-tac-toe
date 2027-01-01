# =============================================================================
# Project: Tic-Tac-Toe
# Authors: Vernon Pitney, Joseph Pitney
# Language: Python
# Description: A two-player, terminal-based Tic-Tac-Toe game built in Python.
# =============================================================================

from board import Board

player_one = input("Enter player 1 name: ");
player_two = input("Enter player 2 name: ");

print(f"Welcome {player_one} and {player_two} to Tic-Tac-Toe!\n")

if input("Enter \"START\" to play: ").upper() == "START":
	print("Game has started")
	game_loop = True
	game_board = Board()	
	game_board.print_board()
	
#	while game_loop:
		# Write game loop logic here
