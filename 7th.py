board=[
  [" "," "," "],
  [" "," "," "],
  [" "," "," "]
]
def display_board():
  print()
  print("    1  2  3")
  print("  ------------")

  for i in range(3):
    print(f"{i+1} | {board[i][0]} | {board[i][1]} | {board[i][2]} |")
    print("  -----------")

def check_winner(player):
  for row in board:
    if row[0] ==player and row[1] ==player and row[2] == player:
      return True

  for col in range(3):
    if(
      board[0][col] == player
      and board[1][col] == player
      and board[2][col] == player
    ):
      return True

  if(
    board[0][0] == player
    and board[1][1] == player
    and board[2][2] == player
  ):
    return True

  if (
        board[0][2] == player
        and board[1][1] == player
        and board[2][0] == player
    ):
    return True
      

  return False

def board_full():
  for row in board:
    for cell in row:
      if cell == " ":
        return False

  return True

current_player="X"

print("=" * 35)
print("     TIC TAC TOE")
print("="* 35)

while True:
  display_board()
  print(f"\nPlayer {current_player}'s turn")

  try:
    row = int(input("Enter row (1-3):"))-1
    col = int(input("Enter the (1-3):"))-1

    if row <0 or row >2 or col < 0 or col >2:
      print(" Choose a number between 1 and 3.")

      continue
    if board[row][col] !=" ":
      print("That position is already occupied.")
      continue

    board[row][col] = current_player
  except ValueError:
    print("Please enter numbers only.")
    continue
  if check_winner(current_player):
    display_board()
    print(f"\n Player {current_player}wins!")
    break
  if board_full():
    display_board()
    print("\n It's a draw")
    break
  if current_player =="X":
    current_player ="O"
  else:
    current_player ="X"

print("\n Thanks for playing")

