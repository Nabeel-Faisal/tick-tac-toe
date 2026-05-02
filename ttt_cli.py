#!/usr/bin/env python3
"""
Tic-Tac-Toe (final)

Features:
- Interactive CLI: two-player or single-player vs AI
- AI options: random (easy) and unbeatable (minimax)
- Non-interactive demo mode: runs AI vs AI games and prints results

Run examples:
- Interactive: python ttt_final.py
- Demo:        python ttt_final.py --demo --games 5
"""
from typing import List, Optional
import random
import argparse
import time


def make_board() -> List[str]:
    return [" "] * 9


def print_board(board: List[str]) -> None:
    def cell(i: int) -> str:
        return board[i] if board[i] != ' ' else str(i + 1)

    print()
    print(f" {cell(0)} | {cell(1)} | {cell(2)} ")
    print("---+---+---")
    print(f" {cell(3)} | {cell(4)} | {cell(5)} ")
    print("---+---+---")
    print(f" {cell(6)} | {cell(7)} | {cell(8)} ")
    print()


def check_winner(board: List[str]) -> Optional[str]:
    wins = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6),
    ]
    for a, b, c in wins:
        if board[a] != ' ' and board[a] == board[b] == board[c]:
            return board[a]
    return None


def board_full(board: List[str]) -> bool:
    return all(c != ' ' for c in board)


def prompt_move(player: str, board: List[str]) -> int:
    while True:
        resp = input(f"Player {player}, enter move (1-9) or 'q' to quit: ").strip()
        if resp.lower() == 'q':
            raise KeyboardInterrupt
        if not resp.isdigit():
            print("Please enter a number 1-9.")
            continue
        pos = int(resp)
        if pos < 1 or pos > 9:
            print("Position must be between 1 and 9.")
            continue
        idx = pos - 1
        if board[idx] != ' ':
            print("Cell already occupied. Pick another.")
            continue
        return idx


def ai_move(board: List[str], ai_player: str, mode: str = 'random') -> int:
    empties = [i for i, c in enumerate(board) if c == ' ']
    if not empties:
        raise ValueError("No moves available")
    if mode == 'random':
        return random.choice(empties)

    # Minimax for unbeatable AI
    opponent = 'O' if ai_player == 'X' else 'X'

    def minimax(b: List[str], player: str):
        winner = check_winner(b)
        if winner == ai_player:
            return 1, None
        if winner == opponent:
            return -1, None
        if board_full(b):
            return 0, None

        best_score = -2 if player == ai_player else 2
        best_move = None
        for i in range(9):
            if b[i] == ' ':
                b[i] = player
                score, _ = minimax(b, opponent if player == ai_player else ai_player)
                b[i] = ' '
                if player == ai_player:
                    if score > best_score:
                        best_score = score
                        best_move = i
                else:
                    if score < best_score:
                        best_score = score
                        best_move = i
        return best_score, best_move

    _, move = minimax(board[:], ai_player)
    if move is None:
        return random.choice(empties)
    return move


def two_player_game() -> None:
    board = make_board()
    current = 'X'
    try:
        while True:
            print_board(board)
            move = prompt_move(current, board)
            board[move] = current
            winner = check_winner(board)
            if winner:
                print_board(board)
                print(f"Player {winner} wins!")
                return
            if board_full(board):
                print_board(board)
                print("It's a draw!")
                return
            current = 'O' if current == 'X' else 'X'
    except KeyboardInterrupt:
        print("\nGame aborted.")


def single_player_game(ai_mode: str, human_first: bool) -> None:
    board = make_board()
    human = 'X' if human_first else 'O'
    ai_player = 'O' if human == 'X' else 'X'
    current = 'X'
    try:
        while True:
            print_board(board)
            if current == human:
                move = prompt_move(current, board)
            else:
                print("AI is thinking...")
                move = ai_move(board, ai_player, ai_mode)
            board[move] = current
            winner = check_winner(board)
            if winner:
                print_board(board)
                if winner == human:
                    print("You win!")
                else:
                    print("AI wins!")
                return
            if board_full(board):
                print_board(board)
                print("It's a draw!")
                return
            current = 'O' if current == 'X' else 'X'
    except KeyboardInterrupt:
        print("\nGame aborted.")


def ai_vs_ai(ai1_mode: str, ai2_mode: str, first: str = 'X') -> str:
    board = make_board()
    current = first
    while True:
        if current == 'X':
            move = ai_move(board, 'X', ai1_mode)
        else:
            move = ai_move(board, 'O', ai2_mode)
        board[move] = current
        winner = check_winner(board)
        if winner:
            return winner
        if board_full(board):
            return 'D'
        current = 'O' if current == 'X' else 'X'


def demo(n: int = 3, delay: float = 0.15) -> None:
    print(f"Running {n} demo games: Unbeatable (X) vs Random (O)")
    results = {'X': 0, 'O': 0, 'D': 0}
    for i in range(n):
        print(f"\nGame {i+1}")
        winner = ai_vs_ai('unbeatable', 'random', first='X')
        results[winner] += 1
        print(f"Result: {'Draw' if winner == 'D' else winner + ' wins'}")
        time.sleep(delay)

    print("\nSummary:")
    print(f" Unbeatable (X) wins: {results['X']}")
    print(f" Random (O) wins:     {results['O']}")
    print(f" Draws:               {results['D']}")


def main() -> None:
    print("Tic-Tac-Toe (CLI)")
    print("Enter 'q' to quit at any prompt.")
    while True:
        mode = None
        while mode not in ('1', '2'):
            print("Choose mode:\n 1) Two players\n 2) Single-player vs AI")
            mode = input("Mode (1/2): ").strip()
            if mode.lower() == 'q':
                print("Goodbye")
                return

        if mode == '1':
            two_player_game()
        else:
            ai_choice = None
            while ai_choice not in ('1', '2'):
                print("Choose AI:\n 1) Random (easy)\n 2) Unbeatable (minimax)")
                ai_choice = input("AI (1/2): ").strip()
                if ai_choice.lower() == 'q':
                    print("Goodbye")
                    return
            ai_mode = 'random' if ai_choice == '1' else 'unbeatable'

            first = None
            while first not in ('1', '2'):
                print("Who goes first?\n 1) You (X)\n 2) AI (X)")
                first = input("First (1/2): ").strip()
                if first.lower() == 'q':
                    print("Goodbye")
                    return
            human_first = first == '1'
            single_player_game(ai_mode, human_first)

        try:
            again = input("Play again? (y/n): ").strip().lower()
        except KeyboardInterrupt:
            print("\nBye")
            return
        if again not in ('y', 'yes'):
            print("Goodbye")
            return


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Tic-Tac-Toe CLI')
    parser.add_argument('--demo', action='store_true', help='Run non-interactive AI demo games')
    parser.add_argument('--games', type=int, default=3, help='Number of demo games')
    args = parser.parse_args()
    if args.demo:
        demo(args.games)
    else:
        main()
