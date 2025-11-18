import time


class TypingTest:
    def __init__(self, sample_text: str):
        self.sample_text = sample_text
        self.start_time = None
        self.end_time = None

    def start(self):
        """Start the timer."""
        self.start_time = time.perf_counter()

    def stop(self):
        """Stop the timer."""
        self.end_time = time.perf_counter()

    def elapsed_time(self):
        """Return time in seconds."""
        if self.start_time and self.end_time:
            return self.end_time - self.start_time
        return 0

    def calculate_wpm(self):
        """Calculate words per minute."""
        elapsed = self.elapsed_time()
        if elapsed == 0:
            return 0
        words = len(self.sample_text.split())
        return round((words / elapsed) * 60, 2)

    def accuracy(self, typed_text: str):
        """Percentage of characters typed correctly."""
        matches = sum(1 for a, b in zip(self.sample_text, typed_text) if a == b)
        return round((matches / len(self.sample_text)) * 100, 2)