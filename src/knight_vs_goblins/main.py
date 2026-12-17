from .Board import Board

DIMENSIONS_N = 16  # N * N


board = Board(DIMENSIONS_N)

print("BOARD")
print("|-------------|")
board.print_board()
