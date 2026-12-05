import math

ROWS = 6
COLS = 7

def create_board():
    return [[' ' for _ in range(COLS)] for _ in range(ROWS)]

def print_board(board):
    for row in board:
        print('|' + '|'.join(row) + '|')
    print(' ' + ' '.join(str(i) for i in range(COLS)))
    print()

def get_valid_locations(board):
    return [c for c in range(COLS) if board[0][c] == ' ']

def get_next_open_row(board, col):
    for r in range(ROWS-1, -1, -1):
        if board[r][col] == ' ':
            return r
    return None

def drop_piece(board, row, col, piece):
    board[row][col] = piece

def is_winning_move(board, piece):
    for c in range(COLS-3):
        for r in range(ROWS):
            if board[r][c] == piece and board[r][c+1] == piece and board[r][c+2] == piece and board[r][c+3] == piece:
                return True
    for c in range(COLS):
        for r in range(ROWS-3):
            if board[r][c] == piece and board[r+1][c] == piece and board[r+2][c] == piece and board[r+3][c] == piece:
                return True
    # Check positively sloped diagonals
    for c in range(COLS-3):
        for r in range(ROWS-3):
            if board[r][c] == piece and board[r+1][c+1] == piece and board[r+2][c+2] == piece and board[r+3][c+3] == piece:
                return True
    for c in range(COLS-3):
        for r in range(3, ROWS):
            if board[r][c] == piece and board[r-1][c+1] == piece and board[r-2][c+2] == piece and board[r-3][c+3] == piece:
                return True
    return False

def evaluate_window(window, piece):
    score = 0
    opp_piece = 'X' if piece == 'O' else 'O'
    if window.count(piece) == 4:
        score += 100
    elif window.count(piece) == 3 and window.count(' ') == 1:
        score += 5
    elif window.count(piece) == 2 and window.count(' ') == 2:
        score += 2
    if window.count(opp_piece) == 3 and window.count(' ') == 1:
        score -= 4
    return score

def score_position(board, piece):
    score = 0
    center_array = [board[r][COLS//2] for r in range(ROWS)]
    center_count = center_array.count(piece)
    score += center_count * 3

    for r in range(ROWS):
        row_array = board[r]
        for c in range(COLS-3):
            window = row_array[c:c+4]
            score += evaluate_window(window, piece)
    for c in range(COLS):
        col_array = [board[r][c] for r in range(ROWS)]
        for r in range(ROWS-3):
            window = col_array[r:r+4]
            score += evaluate_window(window, piece)
    for r in range(ROWS-3):
        for c in range(COLS-3):
            window = [board[r+i][c+i] for i in range(4)]
            score += evaluate_window(window, piece)
    for r in range(ROWS-3):
        for c in range(COLS-3):
            window = [board[r+3-i][c+i] for i in range(4)]
            score += evaluate_window(window, piece)
    return score

def is_terminal_node(board):
    return is_winning_move(board, 'X') or is_winning_move(board, 'O') or len(get_valid_locations(board)) == 0

def alphabeta(board, depth, alpha, beta, maximizingPlayer):
    valid_locations = get_valid_locations(board)
    is_terminal = is_terminal_node(board)
    if depth == 0 or is_terminal:
        if is_terminal:
            if is_winning_move(board, 'O'):
                return 100000000000000
            elif is_winning_move(board, 'X'):
                return -10000000000000
            else: 
                return 0
        else: 
            return score_position(board, 'O')

    if maximizingPlayer:
        value = -math.inf
        for col in valid_locations:
            row = get_next_open_row(board, col)
            temp_board = [r[:] for r in board]
            drop_piece(temp_board, row, col, 'O')
            value = max(value, alphabeta(temp_board, depth-1, alpha, beta, False))
            alpha = max(alpha, value)
            if alpha >= beta:
                break
        return value
    else:
        value = math.inf
        for col in valid_locations:
            row = get_next_open_row(board, col)
            temp_board = [r[:] for r in board]
            drop_piece(temp_board, row, col, 'X')
            value = min(value, alphabeta(temp_board, depth-1, alpha, beta, True))
            beta = min(beta, value)
            if beta <= alpha:
                break
        return value

def get_best_move(board, depth):
    valid_locations = get_valid_locations(board)
    best_score = -math.inf
    best_col = valid_locations[0]
    for col in valid_locations:
        row = get_next_open_row(board, col)
        temp_board = [r[:] for r in board]
        drop_piece(temp_board, row, col, 'O')
        score = alphabeta(temp_board, depth-1, -math.inf, math.inf, False)
        if score > best_score:
            best_score = score
            best_col = col
    return best_col

def play_interactive_connect_four():
    board = create_board()
    print_board(board)
    
    while not is_terminal_node(board):
        valid_cols = get_valid_locations(board)
        user_col = None
        while user_col not in valid_cols:
            try:
                user_col = int(input(f"Your Turn (X). Enter column {valid_cols}: "))
            except ValueError:
                print("Invalid input. Please enter an integer.")
        
        row = get_next_open_row(board, user_col)
        drop_piece(board, row, user_col, 'X')
        print_board(board)
        
        if is_terminal_node(board):
            break
            

        print("Bot is thinking...")
        bot_col = get_best_move(board, 4)
        row = get_next_open_row(board, bot_col)
        drop_piece(board, row, bot_col, 'O')
        print(f"Bot plays O in column {bot_col}:")
        print_board(board)
        
    if is_winning_move(board, 'X'):
        print("Congratulations! You won!")
    elif is_winning_move(board, 'O'):
        print("Bot wins! Better luck next time.")
    else:
        print("It's a draw!")

play_interactive_connect_four()