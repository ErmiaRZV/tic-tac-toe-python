import random
import time

class ticTacToe:
    """
    A class that represents a Tic Tac Toe game.
    Supports two modes: Human vs Bot and Human vs Human.
    """

    def __init__(self, game_mode='HUMAN_vs_BOT'):
        """
        Initialize the game board and settings.
        :param game_mode: Determines the game type.
        """
        self.board = [' ' for _ in range(9)]
        self.game_mode = game_mode
        self.current_turn = self.starter()

    def show_board(self):
        """Display the current board state in a 3x3 format."""
        for i in range(3):
            print('|'.join(self.board[i*3:(i+1)*3]))
            if i < 2:
                print('-' * 5)

    def starter(self):
        """Randomly choose who starts first: X or O."""
        return random.choice(['X', 'O'])

    def make_move(self, position, player):
        """
        Place a player's mark on the board.
        :param position: Number from 1 to 9.
        :param player: 'X' or 'O'
        :return: True if successful, False otherwise.
        """
        if position < 1 or position > 9 or not isinstance(position, int):
            print("Invalid position. Choose a number between 1 and 9.")
            time.sleep(1)
            return False

        if self.board[position-1] == ' ':
            self.board[position-1] = player
            return True

        print("Position already taken. Try again.")
        time.sleep(1)
        return False

    def is_board_full(self):
        """Check if the board is full."""
        return ' ' not in self.board

    def check_winner(self):
        """
        Check all winning combinations.
        :return: 'X', 'O', 'Draw', or None if no result yet.
        """
        winning_combinations = [
            [0, 1, 2], [3, 4, 5], [6, 7, 8],
            [0, 3, 6], [1, 4, 7], [2, 5, 8],
            [0, 4, 8], [2, 4, 6]
        ]

        for combo in winning_combinations:
            if self.board[combo[0]] == self.board[combo[1]] == self.board[combo[2]] != ' ':
                return self.board[combo[0]]

        if self.is_board_full():
            return 'Draw'

        return None

    def bot_move(self):
        """
        Choose a random available position for bot.
        :return: index of empty cell
        """
        available_positions = [i for i, spot in enumerate(self.board) if spot == ' ']
        return random.choice(available_positions) if available_positions else None

    def human_vs_bot(self):
        """
        Main game loop for Human vs Bot mode.
        Manages turns, printing, and checking results.
        """
        player = input("Choose your side (X/O): ").upper()
        while player not in ['X', 'O']:
            player = input("Invalid choice. Choose your side (X/O): ").upper()

        bot = 'O' if player == 'X' else 'X'
        starter = self.starter()
        self.current_turn = starter

        # If bot starts first
        if starter == bot:
            print(f"Bot ({bot}) starts first.")
            time.sleep(1)
            bot_position = self.bot_move()
            self.make_move(bot_position+1, bot)
            winner = self.check_winner()
            if winner:
                self.show_board()
                print(f"{bot} wins!")
                return
            self.current_turn = player

        # Main loop
        while True:
            if self.current_turn == player:
                self.show_board()
                try:
                    position = int(input(f"Your turn ({player}). Choose position (1-9): "))
                except ValueError:
                    print("Invalid input. Please enter a number.")
                    time.sleep(1)
                    continue

                if self.make_move(position, player):
                    winner = self.check_winner()
                    if winner:
                        self.show_board()
                        print("It's a draw!" if winner == 'Draw' else f"{winner} wins!")
                        break
                    self.current_turn = bot
            else:
                bot_position = self.bot_move()
                self.make_move(bot_position+1, bot)
                winner = self.check_winner()
                if winner:
                    self.show_board()
                    print("It's a draw!" if winner == 'Draw' else f"{winner} wins!")
                    break
                self.current_turn = player

    def human_vs_human(self):
        """
        Main game loop for Human vs Human mode.
        """
        player1 = 'X'
        player2 = 'O'
        self.current_turn = self.starter()

        while True:
            self.show_board()
            current = player1 if self.current_turn == player1 else player2
            try:
                position = int(input(f"Player's turn ({current}). Choose position (1-9): "))
            except:
                print("Invalid input. Please enter a number.")
                time.sleep(1)
                continue

            if self.make_move(position, current):
                winner = self.check_winner()
                if winner:
                    self.show_board()
                    print("It's a draw!" if winner == 'Draw' else f"{winner} wins!")
                    break
                self.current_turn = player2 if current == player1 else player1

    def play(self):
        """Launch the selected game mode."""
        if self.game_mode == 'HUMAN_vs_BOT':
            self.human_vs_bot()
        elif self.game_mode == 'HUMAN_vs_HUMAN':
            self.human_vs_human()


if __name__ == "__main__":
    game_mode = input("Select game mode (1: HUMAN vs BOT, 2: HUMAN vs HUMAN): ")
    if game_mode == '1':
        game = ticTacToe(game_mode='HUMAN_vs_BOT')
    elif game_mode == '2':
        game = ticTacToe(game_mode='HUMAN_vs_HUMAN')
    else:
        print("Invalid selection. Defaulting to HUMAN vs BOT.")
        game = ticTacToe(game_mode='HUMAN_vs_BOT')
    game.play()
