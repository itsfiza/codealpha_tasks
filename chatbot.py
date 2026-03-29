import tkinter as tk
# Function to generate response
def get_response(user_input):
    user_input = user_input.lower()

    if "hello" in user_input or "hi" in user_input:
        return "Hi there! 👋"
    
    elif "how are you" in user_input:
        return "I'm doing great! Thanks for asking 😊"
    
    elif "your name" in user_input:
        return "I'm your Python chatbot 🤖"
    
    elif "bye" in user_input or "goodbye" in user_input:
        return "Goodbye! Have a nice day 👋"
    
    elif "thank" in user_input:
        return "You're welcome 😄"
    
    elif "what are you doing" in user_input:
        return "I'm chatting with you 😎"
    
    elif "who made you" in user_input:
        return "I was created using Python 💻"
    
    elif "help" in user_input:
        return "You can say things like: hello, how are you, bye, thanks, etc."
    
    elif "weather" in user_input:
        return "I can't check real weather, but I hope it's nice outside 🌤️"
    
    elif "age" in user_input:
        return "I don't have an age, I'm just code 😄"
    
    elif "favorite color" in user_input:
        return "I like blue 💙"
    
    elif "joke" in user_input:
        return "Why did the programmer quit his job? Because he didn't get arrays 😂"
    
    elif "study" in user_input or "exam" in user_input:
        return "Stay focused and do your best! You got this 💪"
    
    else:
        return "Sorry, I don't understand 😅"

# Send message function
def send_message():
    user_input = entry.get()
    entry.delete(0, tk.END)

    chat_box.config(state=tk.NORMAL)
    chat_box.insert(tk.END, "You: " + user_input + "\n")

    reply = get_response(user_input)

    chat_box.insert(tk.END, "Bot: " + reply + "\n\n")
    chat_box.config(state=tk.DISABLED)
    chat_box.yview(tk.END)

# Create window
root = tk.Tk()
root.title("Chatbot")
root.geometry("450x500")
root.config(bg="#1e1e2f")
title = tk.Label(root, text="🤖 Chatbot", font=("Arial", 18, "bold"),
bg="#1e1e2f", fg="#00ffcc")
title.pack(pady=10)
# Chat box
chat_box = tk.Text(root, height=20, width=50, state=tk.DISABLED,
bg="#2b2b3c", fg="white", font=("Arial", 11))
chat_box.pack(pady=10)
entry = tk.Entry(root, font=("Arial", 14))
entry.pack(pady=5)
# Button
send_btn = tk.Button(root, text="Send", font=("Arial", 12, "bold"),
bg="#4CAF50", fg="white", command=send_message)
send_btn.pack(pady=10)
root.bind("<Return>", lambda event: send_message())
root.mainloop()