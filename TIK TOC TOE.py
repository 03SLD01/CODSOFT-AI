import tkinter as tk
from tkinter import messagebox
import math

# Game state
board = [' ' for _ in range(9)]
buttons = []

# Winner check
def check_winner(player):
    win_combos = [
        [0,1,2], [3,4,5], [6,7,8],
        [0,3,6], [1,4,7], [2,5,8],
        [0,4,8], [2,4,6]
    ]
    return any(all(board[i] == player for i in combo) for combo in win_combos)

# Full board check
def is_full():
    return ' ' not in board

# Minimax AI
def minimax(is_maximizing):
    if check_winner('O'):
        return 1
    elif check_winner('X'):
        return -1
    elif is_full():
        return 0

    if is_maximizing:
        best = -math.inf
        for i in range(9):
            if board[i] == ' ':
                board[i] = 'O'
                score = minimax(False)
                board[i] = ' '
                best = max(score, best)
        return best
    else:
        best = math.inf
        for i in range(9):
            if board[i] == ' ':
                board[i] = 'X'
                score = minimax(True)
                board[i] = ' '
                best = min(score, best)
        return best

# AI best move
def best_move():
    best_score = -math.inf
    move = None
    for i in range(9):
        if board[i] == ' ':
            board[i] = 'O'
            score = minimax(False)
            board[i] = ' '
            if score > best_score:
                best_score = score
                move = i
    return move

# On click event
def on_click(index):
    if board[index] == ' ' and not check_winner('X') and not check_winner('O'):
        board[index] = 'X'
        buttons[index].config(text='X', state='disabled')

        if check_winner('X'):
            messagebox.showinfo("Game Over", "You Win!")
            disable_all()
            return
        elif is_full():
            messagebox.showinfo("Game Over", "It's a Tie!")
            disable_all()
            return

        ai = best_move()
        board[ai] = 'O'
        buttons[ai].config(text='O', state='disabled')

        if check_winner('O'):
            messagebox.showinfo("Game Over", "AI Wins!")
            disable_all()
        elif is_full():
            messagebox.showinfo("Game Over", "It's a Tie!")
            disable_all()

# Disable all buttons
def disable_all():
    for btn in buttons:
        btn.config(state='disabled')

# Reset game
def reset_game():
    global board
    board = [' ' for _ in range(9)]
    for btn in buttons:
        btn.config(text=' ', state='normal', bg="#1e1e1e", fg="white")

# Medium-sized GUI
root = tk.Tk()
root.title("Tic-Tac-Toe AI (Dark Theme)")
root.geometry("600x700")
root.configure(bg='#121212')

# Frame setup
frame = tk.Frame(root, bg="#121212")
frame.pack(expand=True, fill='both')

# Grid config
for i in range(3):
    frame.grid_rowconfigure(i, weight=1)
    frame.grid_columnconfigure(i, weight=1)

# Button style
button_bg = "#1e1e1e"
button_fg = "white"
hover_bg = "#333333"

# Create 9 buttons
for i in range(9):
    btn = tk.Button(
        frame, text=' ', font=('Arial', 48), bg=button_bg, fg=button_fg,
        activebackground=hover_bg, activeforeground="cyan",
        command=lambda i=i: on_click(i)
    )
    btn.grid(row=i//3, column=i%3, sticky='nsew', padx=4, pady=4)
    buttons.append(btn)

# Reset button
reset_btn = tk.Button(
    root, text="Reset Game", font=("Arial", 20),
    bg="#0d7377", fg="white", activebackground="#14ffec",
    command=reset_game
)
reset_btn.pack(pady=15)

root.mainloop()
