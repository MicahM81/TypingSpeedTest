import tkinter as tk
from samples import get_random_sample
from logic import TypingTest


class TypingSpeedApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Typing Speed Test")
        self.root.geometry("700x400")

        self.sample_text = get_random_sample()
        self.test = TypingTest(self.sample_text)
        self.test_started = False

        self.build_ui()

    def build_ui(self):
        # Sample text
        self.sample_label = tk.Label(
            self.root,
            text=self.sample_text,
            wraplength=650,
            font=("Arial", 14)
        )
        self.sample_label.pack(pady=20)

        # Text entry field
        self.entry = tk.Text(self.root, height=5, width=80, font=("Arial", 12))
        self.entry.pack()
        self.entry.bind("<KeyRelease>", self.on_key_release)

        # Result label
        self.result_label = tk.Label(self.root, text="", font=("Arial", 14), fg="blue")
        self.result_label.pack(pady=20)

        # Reset button
        reset_btn = tk.Button(self.root, text="New Test", command=self.new_test)
        reset_btn.pack()

    def on_key_release(self, event):
        text = self.entry.get("1.0", tk.END).strip()

        # Start timer on first keystroke
        if not self.test_started and text:
            self.test.start()
            self.test_started = True

        # End test when they match exactly
        if text == self.sample_text:
            self.test.stop()

            elapsed = self.test.elapsed_time()
            wpm = self.test.calculate_wpm()
            accuracy = self.test.accuracy(text)

            self.result_label.config(
                text=f"Time: {elapsed:.2f}s | WPM: {wpm} | Accuracy: {accuracy}%"
            )

    def new_test(self):
        self.sample_text = get_random_sample()
        self.test = TypingTest(self.sample_text)
        self.test_started = False

        self.sample_label.config(text=self.sample_text)
        self.entry.delete("1.0", tk.END)
        self.result_label.config(text="")

    def run(self):
        self.root.mainloop()
