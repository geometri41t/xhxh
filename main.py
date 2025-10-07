def print_board(board):
    print("\n")
    for row in board:
        print(" | ".join(row))
        print("-" * 9)
    print("\n")


def check_win(board, player):
    for row in board:
        if all(s == player for s in row):
            return True
    for col in range(3):
        if all(board[row][col] == player for row in range(3)):
            return True
    if all(board[i][i] == player for i in range(3)) or all(board[i][2 - i] == player for i in range(3)):
        return True
    return False


def check_draw(board):
    return all(cell != " " for row in board for cell in row)


def main():
    board = [[" " for _ in range(3)] for _ in range(3)]
    current_player = "X"

    while True:
        print_board(board)
        print(f"Хід гравця {current_player}")
        try:
            row = int(input("Введіть номер рядка (1-3): ")) - 1
            col = int(input("Введіть номер стовпця (1-3): ")) - 1
        except ValueError:
            print("Будь ласка, вводьте числа від 1 до 3.")
            continue

        if row not in range(3) or col not in range(3):
            print("Невірні координати. Спробуйте ще раз.")
            continue
        if board[row][col] != " ":
            print("Ця клітинка вже зайнята. Спробуйте ще раз.")
            continue

        board[row][col] = current_player

        if check_win(board, current_player):
            print_board(board)
            print(f"Гравець {current_player} переміг!")
            break
        if check_draw(board):
            print_board(board)
            print("Нічия!")
            break

        current_player = "O" if current_player == "X" else "X"


if __name__ == "__main__":
    main()


