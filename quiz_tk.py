import tkinter as tk

root = tk.Tk()
root.title("簡単クイズ")
root.minsize(500, 400)

selected = tk.StringVar()
selected.set("A")

question_label = tk.Label(root, text="", font=("Arial", 12))

radio_frame = tk.Frame(root)
radio1 = tk.Radiobutton(radio_frame, text="選択肢 A", variable=selected, value="A")
radio2 = tk.Radiobutton(radio_frame, text="選択肢 B", variable=selected, value="B")
radio3 = tk.Radiobutton(radio_frame, text="選択肢 C", variable=selected, value="C")

def start_quiz(event):
    start_bu.pack_forget()

    question_label.config(text="Q1: Pythonの拡張子は？")
    question_label.pack(pady=10)

    radio1.pack(side="left", padx=10)
    radio2.pack(side="left", padx=10)
    radio3.pack(side="left", padx=10)
    radio_frame.pack(pady=10)

    btn = tk.Button(root, text="解答する")
    btn.pack()

start_bu = tk.Button(text="START")
start_bu.bind("<1>", start_quiz)
start_bu.pack(pady=30)

root.mainloop()