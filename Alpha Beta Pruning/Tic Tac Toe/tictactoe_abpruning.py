import math

def print_board(board):
    for i, row in enumerate(board):
        print(f" {row[0]} | {row[1]} | {row[2]} ")
        if i < 2:
            print("-----------")
    print()

def check_winner(board):
    for i in range(3):
        if board[i][0] == board[i][1] == board[i][2] and board[i][0] != ' ':
            return board[i][0]
        if board[0][i] == board[1][i] == board[2][i] and board[0][i] != ' ':
            return board[0][i]
    if board[0][0] == board[1][1] == board[2][2] and board[0][0] != ' ':
        return board[0][0]
    if board[0][2] == board[1][1] == board[2][0] and board[0][2] != ' ':
        return board[0][2]
    return None

def is_board_full(board):
    return all(cell != ' ' for row in board for cell in row)

def get_empty_cells(board):
    return [(r, c) for r in range(3) for c in range(3) if board[r][c] == ' ']

def alphabeta(board, depth, alpha, beta, maximizingPlayer):
    winner = check_winner(board)
    if winner == 'O':
        return 10 - depth
    elif winner == 'X':
        return depth - 10 
    elif is_board_full(board):
        return 0

    if maximizingPlayer:
        value = -math.inf
        for r, c in get_empty_cells(board):
            board[r][c] = 'O'
            value = max(value, alphabeta(board, depth + 1, alpha, beta, False))
            board[r][c] = ' '
            alpha = max(alpha, value)
            if alpha >= beta:
                break
        return value
    else:
        value = math.inf
        for r, c in get_empty_cells(board):
            board[r][c] = 'X'
            value = min(value, alphabeta(board, depth + 1, alpha, beta, True))
            board[r][c] = ' '
            beta = min(beta, value)
            if beta <= alpha:
                break 
        return value

def get_best_move(board):
    best_val = -math.inf
    best_move = None
    for r, c in get_empty_cells(board):
        board[r][c] = 'O'
        move_val = alphabeta(board, 0, -math.inf, math.inf, False)
        board[r][c] = ' '
        if move_val > best_val:
            best_val = move_val
            best_move = (r, c)
    return best_move

def play_interactive_tic_tac_toe():
    board = [[' ' for _ in range(3)] for _ in range(3)]
    print_board(board)
    
    while not is_board_full(board) and not check_winner(board):
        valid_moves = get_empty_cells(board)
        r, c = -1, -1
        while (r, c) not in valid_moves:
            try:
                r = int(input("Enter row (0-2): "))
                c = int(input("Enter col (0-2): "))
                if (r, c) not in valid_moves:
                    print("That spot is taken or invalid. Try again.")
            except ValueError:
                print("Please enter valid integers.")
                
        board[r][c] = 'X'
        print_board(board)
        
        if check_winner(board) or is_board_full(board):
            break
            
        print("Bot is thinking...")
        bot_move = get_best_move(board)
        if bot_move:
            board[bot_move[0]][bot_move[1]] = 'O'
            print(f"Bot places O at ({bot_move[0]}, {bot_move[1]}):")
            print_board(board)
            
    winner = check_winner(board)
    if winner == 'X':
        print("Congratulations! You won!")
    elif winner == 'O':
        print("Bot wins! Better luck next time.")
    else:
        print("It's a draw!")

play_interactive_tic_tac_toe()