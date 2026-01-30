# Tic-Tac-Toe 井字遊戲（雙人版）

def print_board(board):
    print()
    print(f" {board[0]} | {board[1]} | {board[2]} ")
    print("---+---+---")
    print(f" {board[3]} | {board[4]} | {board[5]} ")
    print("---+---+---")
    print(f" {board[6]} | {board[7]} | {board[8]} ")
    print()

def check_winner(board, player):
    win_conditions = [
        [0,1,2], [3,4,5], [6,7,8],  # 橫
        [0,3,6], [1,4,7], [2,5,8],  # 直
        [0,4,8], [2,4,6]            # 斜線
    ]
    for condition in win_conditions:
        if all(board[i] == player for i in condition):
            return True
    return False

def is_draw(board):
    return " " not in board

def tic_tac_toe():
    board = [" "] * 9
    current_player = "O"

    print("🎮 歡迎來到井字遊戲（Tic-Tac-Toe）")
    print("玩家 O 先手，玩家 X 後手")
    print("請輸入 1～9 來選擇位置\n")

    while True:
        print_board(board)

        try:
            move = int(input(f"玩家 {current_player}，請選擇位置 (1-9): ")) - 1
            if board[move] != " ":
                print("⚠️ 這個位置已經有人下了，請重試！")
                continue
        except (ValueError, IndexError):
            print("⚠️ 請輸入有效的數字 1～9")
            continue

        board[move] = current_player

        if check_winner(board, current_player):
            print_board(board)
            print(f"🏆 玩家 {current_player} 獲勝！三連勝！")
            break

        if is_draw(board):
            print_board(board)
            print("🤝 平手！棋盤已滿")
            break

        # 換玩家
        current_player = "X" if current_player == "O" else "O"

if __name__ == "__main__":
    tic_tac_toe()
