# ---------------------------------------------------
# CodeAlpha Internship Task 4
# Advanced AI Chatbot with Attractive Modern UI
# ---------------------------------------------------

import tkinter as tk
from tkinter import Canvas
import datetime


# ---------------- Chatbot Logic ----------------
def bot_reply(user_input):
    user_input = user_input.lower()

    if "hello" in user_input or "hi" in user_input:
        return "Hello 😊 How can I help you today?"

    elif "how are you" in user_input:
        return "I'm doing great 😄 Thanks for asking!"

    elif "time" in user_input:
        return "Current Time ⏰: " + datetime.datetime.now().strftime("%I:%M %p")

    elif "date" in user_input:
        return "Today's Date 📅: " + str(datetime.date.today())

    elif "python" in user_input:
        return "Python is used in AI, Web Apps, Automation and Data Science 🚀"

    elif "internship" in user_input:
        return "Internship helps you gain skills & real-world experience 💼"

    elif "help" in user_input:
        return "Ask me: hello, time, date, python, internship, bye 😊"

    elif "bye" in user_input or "exit" in user_input:
        return "Goodbye 👋 Have a nice day!"

    else:
        return "Sorry 😅 I didn't understand that!"


# ---------------- Send Message Function ----------------
def send_message():
    user_text = entry.get()

    if user_text.strip() == "":
        return

    # User message
    chat_box.insert(tk.END, f"🧑 You: {user_text}\n")
    chat_box.tag_add("user", "end-2l", "end-1l")
    chat_box.tag_config("user", justify="right", foreground="green")

    # Bot reply
    reply = bot_reply(user_text)
    chat_box.insert(tk.END, f"🤖 Bot: {reply}\n\n")
    chat_box.tag_add("bot", "end-3l", "end-2l")
    chat_box.tag_config("bot", justify="left", foreground="black")

    entry.delete(0, tk.END)
    chat_box.see(tk.END)

    # Auto close
    if "bye" in user_text.lower() or "exit" in user_text.lower():
        root.after(2000, root.destroy)


# ---------------- Main Window ----------------
root = tk.Tk()
root.title("🤖 AI Chatbot Assistant - CodeAlpha")
root.geometry("700x650")
root.resizable(False, False)

# Gradient Background
canvas = Canvas(root, width=700, height=650)
canvas.pack(fill="both", expand=True)

canvas.create_rectangle(0, 0, 700, 325, fill="#b3e5fc", outline="")
canvas.create_rectangle(0, 325, 700, 650, fill="#d1c4e9", outline="")

# Title
canvas.create_text(
    350, 40,
    text="AI Chatbot Assistant 🤖",
    font=("Helvetica", 22, "bold"),
    fill="#222"
)

# Chat Box
chat_box = tk.Text(
    root,
    width=60,
    height=20,
    font=("Arial", 12),
    wrap="word",
    bg="white",
    border=0
)
chat_box.place(x=70, y=80)

# Scrollbar
scrollbar = tk.Scrollbar(root, command=chat_box.yview)
scrollbar.place(x=630, y=80, height=330)
chat_box.config(yscrollcommand=scrollbar.set)

# Input Box
entry = tk.Entry(
    root,
    width=45,
    font=("Arial", 14),
    bd=2
)
entry.place(x=70, y=450)

# Send Button
send_btn = tk.Button(
    root,
    text="Send 🚀",
    font=("Arial", 12, "bold"),
    bg="#4caf50",
    fg="white",
    width=10,
    command=send_message
)
send_btn.place(x=520, y=447)

# Footer
canvas.create_text(
    350, 610,
    text="CodeAlpha Internship Task 4 | AI Chatbot Project",
    font=("Arial", 10),
    fill="#333"
)

root.mainloop()