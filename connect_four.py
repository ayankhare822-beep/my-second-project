import random, math
def connect_4():
    def check_win(board, player):
        ROWS = len(board)
        COLS = len(board[0])
        for r in range(ROWS):
            for c in range(COLS-3):
                if all(board[r][c+i] == player for i in range(4)):
                    return True
        for c in range(COLS):
            for r in range(ROWS-3):
                if all(board[r+i][c] == player for i in range(4)):
                    return True
        for r in range(ROWS-3):
            for c in range(COLS-3):
                if all(board[r+i][c+i] == player for i in range(4)):
                    return True
        for r in range(3, ROWS):
            for c in range(COLS-3):
                if all(board[r-i][c+i] == player for i in range(4)):
                    return True
        return False
    def drop_piece(board, col, player):
        for r in range(len(board)-1, -1, -1):
            if board[r][col] == 0:
                board[r][col] = player
                return True
        return False
    ROWS = 6
    COLS = 7
    PLAYER = 1
    BOT = 2
    board = [[0] * COLS for _ in range(ROWS)]
    def change_character(cell):
        if cell == 0:
            return '•'
        elif cell == 1:
            return 'X'
        else:
            return 'O'
    def print_board(board):
        print('0 1 2 3 4 5 6')
        for row in board:
            for cell in row:
                print(change_character(cell), end = " ")
            print()
    def bot_medium_move(board, COLS, BOT, PLAYER):
        for col in range(COLS):
            if drop_piece(board, col, BOT):
                if check_win(board, BOT):
                    return
                for r in range(len(board)):
                    if board[r][col] == BOT:
                        board[r][col] = 0
                        break
        for col in range(COLS):
            if drop_piece(board, col, PLAYER):
                if check_win(board, PLAYER):
                    for r in range(len(board)):
                        if board[r][col] == PLAYER:
                            board[r][col] = 0
                            break
                    drop_piece(board, col, BOT)
                    return
                for r in range(len(board)):
                    if board[r][col] == PLAYER:
                        board[r][col] = 0
                        break
        valid_cols = [c for c in range(COLS) if board[0][c] == 0]
        col = random.choice(valid_cols)
        drop_piece(board, col, BOT)
        return
    def get_valid_cols(board, COLS):
        return [c for c in range(COLS) if board[0][c] == 0]
    def is_terminal(board, COLS, ROWS, BOT, PLAYER, check_win):
        return check_win(board, BOT) or check_win(board, PLAYER) or len(get_valid_cols(board, COLS)) == 0
    def score_window(window, BOT, PLAYER):
        score = 0
        if window.count(BOT) == 4:
            score += 100
        elif window.count(BOT) == 3 and window.count(0) == 1:
            score += 5
        elif window.count(BOT) == 2 and window.count(0) == 2:
            score += 2
        if window.count(PLAYER) == 3 and window.count(0) == 1:
            score -= 4
        return score
    def score(board, ROWS, COLS, BOT, PLAYER):
        score = 0
        center_col = [board[r][COLS//2] for r in range(ROWS)]
        score += center_col.count(BOT)*3
        for r in range(ROWS):
            for c in range(COLS-3):
                window = [board[r][c+i] for i in range(4)]
                score += score_window(window, BOT, PLAYER)
        for c in range(COLS):
            for r in range(ROWS-3):
                window = [board[r+i][c] for i in range(4)]
                score += score_window(window, BOT, PLAYER)
        for r in range(ROWS-3):
            for c in range(COLS-3):
                window = [board[r+i][c+i] for i in range(4)]
                score += score_window(window, BOT, PLAYER)
        for r in range(3, ROWS):
            for c in range(COLS-3):
                window = [board[r-i][c+i] for i in range(4)]
                score += score_window(window, BOT, PLAYER)
        return score
    def minimax(board, depth, alpha, beta, maximizing, ROWS, COLS, PLAYER, BOT, check_win, drop_piece):
        valid_cols = get_valid_cols(board, COLS)
        terminal = is_terminal(board, COLS, ROWS, BOT, PLAYER, check_win)
        if depth == 0 or terminal:
            if terminal:
                if check_win(board, BOT):
                    return (None, 1000000)
                elif check_win(board, PLAYER):
                    return (None, -1000000)
                else:
                    return (None, 0)
            return (None, score(board, ROWS, COLS, BOT, PLAYER))
        if maximizing:
            value = -math.inf
            best_col = random.choice(valid_cols)
            for col in valid_cols:
                drop_piece(board, col, BOT)
                _, new_score = minimax(board, depth-1, alpha, beta, False, ROWS, COLS, PLAYER, BOT, check_win, drop_piece)
                for r in range(ROWS):
                    if board[r][col] == BOT:
                        board[r][col] = 0
                        break
                if new_score > value:
                    value = new_score
                    best_col = col
                alpha = max(alpha, value)
                if alpha >= beta:
                    break
            return best_col, value
        else:
            value = math.inf
            best_col = random.choice(valid_cols)
            for col in valid_cols:
                drop_piece(board, col, PLAYER)
                _, new_score = minimax(board, depth-1, alpha, beta, True, ROWS, COLS, PLAYER, BOT, check_win, drop_piece)
                for r in range(ROWS):
                    if board[r][col] == PLAYER:
                        board[r][col] = 0
                        break
                if new_score < value:
                    value = new_score
                    best_col = col
                beta = min(beta, value)
                if alpha >= beta:
                    break
            return best_col, value
    def bot_move_hard(board, ROWS, COLS, PLAYER, BOT, check_win, drop_piece):
        col, _ = minimax(board, 5, -math.inf, math.inf, True, ROWS, COLS, PLAYER, BOT, check_win, drop_piece)
        drop_piece(board, col, BOT)
                
                    
    difficulty_of_bot = input('Do you want to play against an easy, medium, or hard bot? ').strip().lower()
    if difficulty_of_bot == 'easy':
        while True:
            print_board(board)
            try:
                col = int(input('Player, enter choose column (0-6): '))
            except:
                print("Please enter a valid number")
                continue
            
            if not 0 <= col < COLS:
                print('Invalid column.')
                continue
            if not drop_piece(board, col, PLAYER):
                print('Column full')
                continue
            if check_win(board, PLAYER):
                print_board(board)
                print('🎉You have won!')
                break
            
            valid_cols = [c for c in range(COLS) if board[0][c] == 0]
            if not valid_cols:
                print("It's a draw!")
                break
            col = random.choice(valid_cols)
            drop_piece(board, col, BOT)
            if check_win(board, BOT):
                print_board(board)
                print('You have lost.')
                break
        
    elif difficulty_of_bot == 'medium':
        while True:
            print_board(board)
            try:
                col = int(input('Player, enter choose column (0-6): '))
            except:
                print("Please enter a valid number")
                continue
            
            if not 0 <= col < COLS:
                print('Invalid column.')
                continue
            if not drop_piece(board, col, PLAYER):
                print('Column full')
                continue
            if check_win(board, PLAYER):
                print_board(board)
                print('🎉You have won!')
                break
            
            bot_medium_move(board, COLS, BOT, PLAYER)
            if check_win(board, BOT):
                print_board(board)
                print('You have lost!')
                break
    elif difficulty_of_bot == "hard":
        while True:
            print_board(board)
            try:
                col = int(input('Player, enter choose column (0-6): '))
            except:
                print("Please enter a valid number")
                continue
            
            if not 0 <= col < COLS:
                print('Invalid column.')
                continue
            if not drop_piece(board, col, PLAYER):
                print('Column full')
                continue
            if check_win(board, PLAYER):
                print_board(board)
                print('🎉You have won!')
                break
            
            bot_move_hard(board, ROWS, COLS, PLAYER, BOT, check_win, drop_piece)
            if check_win(board, BOT):
                print_board(board)
                print('You have lost!')
                break
        
        
        
        
connect_4()



