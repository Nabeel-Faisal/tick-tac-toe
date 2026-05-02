#!/usr/bin/env python3
"""
Simple CLI Tic-Tac-Toe

Run: python ttt.py

Controls:
- Enter a cell number 1-9 to place your mark. Cells are numbered like this:
    1 | 2 | 3
    4 | 5 | 6
    7 | 8 | 9
- Press Ctrl+C or enter 'q' to quit.

Two local players alternate: X goes first, then O.
"""
from typing import List, Optional


def make_board() -> List[str]:
    # board is a list of 9 strings: ' ' for empty, 'X' or 'O'
    return [" "] * 9


def print_board(board: List[str]) -> None:
    # prints a user-friendly board with indices for empty cells
    def cell(i: int) -> str:
        return board[i] if board[i] != " " else str(i + 1)

    print()
    print(f" {cell(0)} | {cell(1)} | {cell(2)} ")
    print("---+---+---")
    print(f" {cell(3)} | {cell(4)} | {cell(5)} ")
    print("---+---+---")
    print(f" {cell(6)} | {cell(7)} | {cell(8)} ")
    print()


def check_winner(board: List[str]) -> Optional[str]:
    # Returns 'X' or 'O' if there's a winner, or None otherwise
    wins = [
        (0, 1, 2),
        (3, 4, 5),
        (6, 7, 8),
        (0, 3, 6),
        (1, 4, 7),
        (2, 5, 8),
        (0, 4, 8),
        (2, 4, 6),
    ]
    for a, b, c in wins:
        if board[a] != ' ' and board[a] == board[b] == board[c]:
            return board[a]
    return None


def board_full(board: List[str]) -> bool:
    return all(cell != ' ' for cell in board)


def prompt_move(player: str, board: List[str]) -> int:
    # Prompt until a valid move (0-8) is returned. Raises KeyboardInterrupt on quit.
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


def play_game() -> None:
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
                break
            if board_full(board):
                print_board(board)
                print("It's a draw!")
                break
            # swap player
            current = 'O' if current == 'X' else 'X'
    except KeyboardInterrupt:
        print("\nGame aborted.")


def main() -> None:
    print("Tic-Tac-Toe (CLI)")
    print("X goes first. Enter 'q' to quit at any time.")
    while True:
        play_game()
        try:
            again = input("Play again? (y/n): ").strip().lower()
        except KeyboardInterrupt:
            print("\nBye")
            return
        if again not in ('y', 'yes'):
            print("Goodbye")
            return


if __name__ == '__main__':
    main()
