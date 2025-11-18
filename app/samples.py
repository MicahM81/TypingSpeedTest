import random

SAMPLES = [
    "The quick brown fox jumps over the lazy dog.",
    "Python makes programming fun and productive.",
    "Typing speed tests help improve accuracy and rhythm.",
    "This is a sample sentence for testing your typing speed."
]

def get_random_sample():
    return random.choice(SAMPLES)