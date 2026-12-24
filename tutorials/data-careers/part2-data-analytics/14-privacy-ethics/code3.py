# Data Careers with Python, lesson 14: Personal data, privacy and fair reporting
# Code sample 3 from the lesson.
# Learn it step by step on https://learningquiz.in

import hashlib

def digest(value, salt=""):
    return hashlib.sha256((salt + value).encode()).hexdigest()[:12]

SALT = "demo-salt-keep-me-secret"                      # in real work: a secret, stored outside the code
email = "asha.rao@example.com"
print("plain hash :", digest(email))
print("salted hash:", digest(email, SALT))

guesses = ["ben.o@example.com", "asha.rao@example.com", "zed@example.com"]
published_plain, published_salted = digest(email), digest(email, SALT)
print("guessed from plain hash :", [g for g in guesses if digest(g) == published_plain])
print("guessed from salted hash:", [g for g in guesses if digest(g) == published_salted])
print("same input, same salt   :", digest(email, SALT) == published_salted)
