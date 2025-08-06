import tkinter as tk
from tkinter import scrolledtext
import time
import datetime

# Rule-based response logic
def get_response(user_input):
    user_input = user_input.lower()
    
    if "hello" in user_input or "hi" in user_input:
        return "Hello! How can I assist you?"
    elif "how are you" in user_input:
        return "I'm just a bot, but I'm functioning as expected!"
    elif "your name" in user_input:
        return "I am a Rule-Based Chatbot."
    elif "time" in user_input:
        return f"The current time is {time.strftime('%I:%M %p')}."
    elif "date" in user_input:
        return f"Today's date is {datetime.datetime.now().strftime('%d %B %Y')}."
    elif "bye" in user_input:
        return "Goodbye! Have a great day!"
    else:
        return "Sorry, I didn't understand that. Try asking something else."

# Send message function
def send_message():
    user_input = user_entry.get()
    if user_input.strip() == "":
        return

    chat_area.config(state=tk.NORMAL)
    chat_area.insert(tk.END, f"You: {user_input}\n", 'user')
    response = get_response(user_input)
    chat_area.insert(tk.END, f"Bot: {response}\n", 'bot')
    chat_area.config(state=tk.DISABLED)
    chat_area.yview(tk.END)
    user_entry.delete(0, tk.END)

# GUI setup
root = tk.Tk()
root.title("Rule-Based Chatbot")
root.configure(bg="#071827")
root.geometry("500x500")
root.eval('tk::PlaceWindow . center')  # Center the window

# Chat display area
chat_area = scrolledtext.ScrolledText(root, wrap=tk.WORD, state=tk.DISABLED, bg="#060104", fg="white", font=("Arial", 12))
chat_area.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

chat_area.tag_config('user', foreground="white")
chat_area.tag_config('bot', foreground="lightgreen")

# User input field
user_entry = tk.Entry(root, font=("Arial", 12), bg="#0E106D")
user_entry.pack(padx=10, pady=(0, 10), fill=tk.X)

# Send button
send_button = tk.Button(root, text="Send", command=send_message, bg="blue", fg="white", font=("Arial", 12))
send_button.pack(pady=(0, 10))

# Bind Enter key to send
root.bind('<Return>', lambda event=None: send_message())

# Start GUI
root.mainloop()
