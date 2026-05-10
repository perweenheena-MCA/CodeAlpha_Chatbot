import tkinter as tk
from tkinter import scrolledtext
from datetime import datetime
import difflib
import speech_recognition as sr
import pyttsx3

# Text-to-speech engine
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

# Chatbot responses
responses = {
    "hello": "Hi there! 👋",
    "hi": "Hello! 😊",
    "how are you": "I'm doing great! How can I help you?",
    "your name": "I'm your AI Chatbot 🤖",
    "internship": "This project is part of CodeAlpha Internship.",
    "time": f"The current time is {datetime.now().strftime('%H:%M:%S')}"
}

# Smart matching using difflib
def get_response(user_input):
    user_input = user_input.lower()

    match = difflib.get_close_matches(user_input, responses.keys(), n=1, cutoff=0.5)

    if match:
        return responses[match[0]]

    return "Sorry, I didn't understand that."

# Send message
def send_message(event=None):
    user_input = entry.get()

    if user_input.strip() == "":
        return

    chat_area.insert(tk.END, "You: " + user_input + "\n")

    response = get_response(user_input)
    chat_area.insert(tk.END, "Bot: " + response + "\n\n")

    speak(response)

    entry.delete(0, tk.END)
    chat_area.yview(tk.END)

# Voice input
def voice_input():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        chat_area.insert(tk.END, "🎤 Listening...\n")
        root.update()

        try:
            audio = recognizer.listen(source)
            text = recognizer.recognize_google(audio)

            entry.delete(0, tk.END)
            entry.insert(0, text)

            send_message()

        except:
            chat_area.insert(tk.END, "Could not understand voice.\n")

# GUI setup
root = tk.Tk()
root.title("Advanced AI Chatbot")
root.geometry("500x550")

# Scrollable chat area
chat_area = scrolledtext.ScrolledText(root, wrap=tk.WORD)
chat_area.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

# Input field
entry = tk.Entry(root)
entry.pack(padx=10, pady=5, fill=tk.X)

# Enter key support
entry.bind("<Return>", send_message)

# Buttons
frame = tk.Frame(root)
frame.pack()

send_btn = tk.Button(frame, text="Send", command=send_message, bg="green", fg="white")
send_btn.pack(side=tk.LEFT, padx=5)

voice_btn = tk.Button(frame, text="🎤 Speak", command=voice_input)
voice_btn.pack(side=tk.LEFT, padx=5)

# Run app
root.mainloop()