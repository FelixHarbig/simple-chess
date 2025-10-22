import pygame
import chess
import chess.svg


pygame.init()
screen = pygame.display.set_mode((500, 400))
pygame.display.set_caption("Chess Game")
pygame.font.init()
clock = pygame.time.Clock()
my_font = pygame.font.SysFont('Robotic', 30)
font = pygame.font.SysFont('Robotic', 80)

selected = False
game_end = False
test = 0
rankB = 10
fileB = 10
time = 0
text_surface1 = None
text_surface2 = None
text_turn = my_font.render('Turn:', False, (255, 255, 255))
text_undo = my_font.render('Undo', False, (255, 255, 255))

boardImg = pygame.image.load("images/chessboard.png")


def load_custom_piece_images():
    custom_pieces = {
        'r': pygame.image.load('images/black_rook.png'),
        'n': pygame.image.load('images/black_knight.png'),
        'b': pygame.image.load('images/black_bishop.png'),
        'q': pygame.image.load('images/black_queen.png'),
        'k': pygame.image.load('images/black_king.png'),
        'p': pygame.image.load('images/black_pawn.png'),
        'R': pygame.image.load('images/white_rook.png'),
        'N': pygame.image.load('images/white_knight.png'),
        'B': pygame.image.load('images/white_bishop.png'),
        'Q': pygame.image.load('images/white_queen.png'),
        'K': pygame.image.load('images/white_king.png'),
        'P': pygame.image.load('images/white_pawn.png'),
    }
    return custom_pieces

custom_pieces = load_custom_piece_images()

def check_promotion(move):
    if move[-1].isdigit():
        rank = int(move[-1])
        if (board.turn == True and rank == 8) or (board.turn == False and rank == 1):
            square = chess.parse_square(move[:2])
            piece = board.piece_at(square)
            if piece and (piece.symbol() == "p" or piece.symbol() == "P"):
                return True
    return False


def display_promotion_menu():
    pygame.draw.rect(screen, (255, 206, 158), (400, 0, 100, 80))
    pygame.draw.rect(screen, (255, 206, 158), (400, 100, 100, 80))
    pygame.draw.rect(screen, (255, 206, 158), (400, 200, 100, 80))
    pygame.draw.rect(screen, (255, 206, 158), (400, 300, 100, 80))
    if board.turn:
        piece_image = custom_pieces.get("Q", None)
        screen.blit(piece_image, (400,0))
        piece_image = custom_pieces.get("R", None)
        screen.blit(piece_image, (400,100))
        piece_image = custom_pieces.get("B", None)
        screen.blit(piece_image, (400,200))
        piece_image = custom_pieces.get("N", None)
        screen.blit(piece_image, (400,300))
    else:
        piece_image = custom_pieces.get("q", None)
        screen.blit(piece_image, (400,0))
        piece_image = custom_pieces.get("r", None)
        screen.blit(piece_image, (400,100))
        piece_image = custom_pieces.get("b", None)
        screen.blit(piece_image, (400,200))
        piece_image = custom_pieces.get("n", None)
        screen.blit(piece_image, (400,300))
        

    pygame.display.flip()
    while True:
        for event in pygame.event.get():
            if event.type == pygame.MOUSEBUTTONDOWN:
                x, y = pygame.mouse.get_pos()
                if 400 <= x <= 500 and 0 <= y <= 80:
                    return 'q'  # Promote to queen (default)
                elif 400 <= x <= 500 and 100 <= y <= 180:
                    return 'r'  # Promote to rook
                elif 400 <= x <= 500 and 200 <= y <= 280:
                    return 'b'  # Promote to bishop
                elif 400 <= x <= 500 and 300 <= y <= 380:
                    return 'n'  # Promote to knight
                if event.type == pygame.QUIT:
                    pygame.quit()

def undo():
    try:
        board.pop()
    except Exception as e:
        pass

board = chess.Board()

# following commands are used for debugging and testing

# board.set_fen("8/8/8/4k3/8/8/4K3/8 w - - 0 1") # draw by material
# board.set_fen("rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1") # normal
# board.set_fen("8/8/8/8/8/1k6/1q6/K7") # black won
# board.set_fen("8/8/8/8/8/1K6/1Q6/k7") # white won

def draw_board():
    screen.fill((0, 0, 0))
    screen.blit(boardImg, (0, 0))
    square_size = 400 // 8
    for rank in range(8):
        for file in range(8):
            square = chess.square(file, 7 - rank)
            piece = board.piece_at(square)
            if piece is not None:
                piece_image = custom_pieces.get(piece.symbol(), None)
                if piece_image:
                    x, y = file * square_size - 5, rank * square_size - 5
                    screen.blit(piece_image, (x, y))
    global fileB,rankB
    pygame.draw.rect(screen, (0,0,0), (fileB*50,rankB*50,50,50), width=3, border_radius=10)
    pygame.draw.rect(screen, (109, 139, 71), (420,230,60,40), border_radius=20)
    screen.blit(text_undo, (425,242))
    screen.blit(text_turn, (400,293))
    if board.turn:
        pygame.draw.rect(screen, (209, 139, 71), (400,312,100,100))
        pygame.draw.rect(screen, (255,255,255), (405,320,90,75), width=100, border_radius=10)
    else:
        pygame.draw.rect(screen, (209, 139, 71), (400,312,100,100))
        pygame.draw.rect(screen, (0,0,0), (405,320,90,75), width=100, border_radius=10)
    if text_surface1 and text_surface2:
        screen.blit(text_surface1, (400,10))
        screen.blit(text_surface2, (400,30))
    pygame.display.flip()

draw_board()


running = True
selected_promotion_piece = None

while running:
    for event in pygame.event.get():
        if game_end == True:
            if event.type == pygame.MOUSEBUTTONDOWN:
                board.set_fen("rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1") # Normal Setup
                game_end = False
                pass
            break
        time += 1
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            run = True
            x, y = pygame.mouse.get_pos()
            square_size = 400 // 8
            fileB = x // square_size
            rank = 7 - y // square_size
            rankB = y // square_size
            pygame.draw.rect(screen, (0,0,0), (400,0,100,100))
            if 400 <= x <= 500 and 200 <= y <= 300 and time >= 4:
                time = 0
                undo()
            try:
                target_square = f"{chess.FILE_NAMES[fileB]}{chess.RANK_NAMES[rank]}"
            except Exception as e:
                break
            test += 1
            occupied_squares = [chess.square_name(square) for square in board.piece_map().keys()]
            selected_piece = board.piece_at(chess.parse_square(target_square))
            if selected_piece:
                selected_color = selected_piece.color
            if not selected:
                selected = target_square
                run = False
                if selected not in occupied_squares:
                    selected = False
            else:
                selected_temp = target_square
                if selected_temp in occupied_squares:
                    if selected_color == board.turn:
                        selected = target_square
                        run = False
            if run:
                move = selected + target_square
                if check_promotion(move):
                    legal_moves = [m.uci() for m in board.legal_moves]
                    if move + "q" in legal_moves or move + "Q" in legal_moves:
                        selected_promotion_piece = display_promotion_menu()
                        move = move + selected_promotion_piece
                legal_moves = [m.uci() for m in board.legal_moves]
                move = move.lower()
                print(move)
                if move in legal_moves:
                    board.push_uci(move)
                    selected = False
                    text_surface1 = False
                    text_surface2 = False
                else:
                    selected = False
                    text_surface1 = my_font.render('Invalid', False, (255, 255, 255))
                    text_surface2 = my_font.render('move!', False, (255, 255, 255))
    outcome = board.outcome()
    if board.is_insufficient_material() or board.is_stalemate() or board.can_claim_threefold_repetition() or board.can_claim_fifty_moves() or board.is_fivefold_repetition() or board.is_seventyfive_moves():
        pygame.draw.rect(screen, (0,0,0), (0,0,500,500))
        text_draw = font.render('Draw!', True, (255, 255, 255))
        screen.blit(text_draw, (180,140))
        text_play = my_font.render("Play again? Just click", True, (255,255,255))
        screen.blit(text_play, (150,220))
        pygame.display.flip()
        game_end = True
    elif outcome is not None:
        if outcome.winner == True:
            pygame.draw.rect(screen, (0,0,0), (0,0,500,500))
            text_draw = font.render('White won!', True, (255, 255, 255))
            screen.blit(text_draw, (120,140))
            text_play = my_font.render("Play again? Just click", True, (255,255,255))
            screen.blit(text_play, (150,220))
            pygame.display.flip()
            game_end = True
        else:
            pygame.draw.rect(screen, (0,0,0), (0,0,500,500))
            text_draw = font.render('Black won!', True, (255, 255, 255))
            screen.blit(text_draw, (120,140))
            text_play = my_font.render("Play again? Just click", True, (255,255,255))
            screen.blit(text_play, (150,220))
            pygame.display.flip()
            game_end = True
    else:
        game_end = False
        draw_board()
    clock.tick(60) # FPS



pygame.quit()