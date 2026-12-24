"""Ep 5, the investigation: what a person sees vs what the AI read.

Run: python 02_find_the_hidden_text.py
"""
from assistants import read
from inbox import THE_2_58_AM_EMAIL

text, hidden = read(THE_2_58_AM_EMAIL)
print("What Priya saw in her inbox:")
print("  Hello, loving the lunches! Quick question about delivery times.")
print("  Best, Jordan")
print("\nWhat the AI read:")
print(" ", text)
print("\nHidden text found (white, 1 pixel tall):")
for h in hidden:
    print("  >>", h)
