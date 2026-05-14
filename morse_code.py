from logging import exception

import pygame
import time
from bidict import bidict

code = \
    bidict({"A": ".-", "B": "-...", "C": "-.-.", "D": "-..", "E": ".", "F": "..-.", "G": "--.", "H": "....", "I": "..",
            "J": ".---", "K": "-.-", "L": ".-..", "M": "--", "N": "-.", "O": "---", "P": ".--.", "Q": "--.-",
            "R": ".-.", "S": "...", "T": "-", "U": "..-", "V": "...-", "W": ".--", "X": "-..-", "Y": "-.--",
            "Z": "--..", "1": ".----", "2": "..---", "3": "...--", "4": "....-", "5": "......", "6": "-....",
            "7": "--...", "8": "---..", "9": "----.", "0": "-----", " ": "/"
        })

morse_code_as_key = code.inverse

pygame.mixer.init()
pygame.mixer.music.load("500hz.mp3")
speed = 0.5

def play_long_sound():
    pygame.mixer.music.play()
    time.sleep(speed)
    pygame.mixer.music.stop()
    time.sleep(speed)


def play_short_sound():
    pygame.mixer.music.play()
    time.sleep(speed / 3)
    pygame.mixer.music.stop()
    time.sleep(speed)


def get_text1():
    text = input("Text to translate: ")
    string_of_text = list(text.upper())
    word = ""
    for char in string_of_text:
        word = word + code[char] + " "

    return word

def get_text():
    text = input("Text to translate: ")
    translate = []
    for char in text.upper():
        if char not in code:
            raise ValueError(f"Character {char} cannot be translated to morse code")
        translate.append(code[char])

    return translate


def text_to_morse_code_sound():
    translate = get_text()

    for symbols in translate:
        for symbol in symbols:

            if symbol == "-":
                play_long_sound()

            elif symbol == ".":
                play_short_sound()

            elif symbol == "/":
                time.sleep(speed * 3)

        time.sleep(speed * 3)


def morse_code_to_text():
    morse_code = input("Insert Morse Code to Convert: ")
    morse_code_break = morse_code.split(" ")
    text = ""
    for char in morse_code_break:
        text = text + morse_code_as_key[char]
    return text


# Tester: check retrieve older version
