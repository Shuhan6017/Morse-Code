"""Fully functioning program that translate Text to morse code text and sound"""
import pygame
import time
import threading

from bidict import bidict

pygame.init()

code = \
    bidict({"A": ".-", "B": "-...", "C": "-.-.", "D": "-..", "E": ".", "F": "..-.", "G": "--.", "H": "....", "I": "..",
            "J": ".---", "K": "-.-", "L": ".-..", "M": "--", "N": "-.", "O": "---", "P": ".--.", "Q": "--.-",
            "R": ".-.", "S": "...", "T": "-", "U": "..-", "V": "...-", "W": ".--", "X": "-..-", "Y": "-.--",
            "Z": "--..", "1": ".----", "2": "..---", "3": "...--", "4": "....-", "5": "......", "6": "-....",
            "7": "--...", "8": "---..", "9": "----.", "0": "-----", " ": "/"
            })

morse_code_as_key = code.inverse

pygame.mixer.init()
try:
    pygame.mixer.music.load("500hz.mp3")
except pygame.error:
    print("Warning! the Audio isn't working")

speed_base = 0.5

# Window size set up
WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Morse Code Translator")

font = pygame.font.Font(None, 48)
small_font = pygame.font.Font(None, 32)

# Color codes tuple in RGB
Black = (0, 0, 0)
Red = (255, 0, 0)
Blue = (0, 0, 255)
Green = (0, 255, 0)
White = (255, 255, 255)
Orange = (255, 153, 51)


def play_long_sound():
    """play sound of 500hz for speed_base time"""
    pygame.mixer.music.play()
    time.sleep(speed_base)
    pygame.mixer.music.stop()
    time.sleep(speed_base)


def play_short_sound():
    """play sound of 500hz for speed_base / 3 time"""
    pygame.mixer.music.play()
    time.sleep(speed_base / 3)
    pygame.mixer.music.stop()
    time.sleep(speed_base)


def play_morse_sequence(text):
    """Takes in text and play the morse code sound"""
    for char in text.upper():
        if char in code:
            for symbol in code[char]:
                if symbol == "-":
                    play_long_sound()
                elif symbol == ".":
                    play_short_sound()
                elif symbol == "/":
                    time.sleep(speed_base * 3)
            time.sleep(speed_base * 3)


# Main Game Loop

def main():
    """Main program: opens a window ask user for text to translate to
    morse code and sound"""
    running = True
    user_text = ""
    morse_output = ""

    clock = pygame.time.Clock()
    while running:
        screen.fill(White)

        for event in pygame.event.get():
            # If the user clicks the 'X' on the window
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    morse_output = ""
                    for char in user_text.upper():
                        if char in code:
                            morse_output += code[char] + " "

                    # Force the screen to draw the dots and dashes
                    output_surface = small_font.render(morse_output, True, Blue)
                    screen.blit(output_surface, (50, 200))
                    pygame.display.flip()

                    # Play the Sound
                    threading.Thread(target=play_morse_sequence, args=(user_text,), daemon=True).start()
                    user_text = ""

                elif event.key == pygame.K_BACKSPACE:
                    user_text = user_text[:-1]
                else:
                    user_text += event.unicode

        instruction = small_font.render("Type text and press ENTER to translate", True, Black)
        screen.blit(instruction, (50, 50))

        pygame.draw.rect(screen, Blue, (40, 90, 520, 50), 2)
        text_surface = font.render(user_text, True, Black)
        screen.blit(text_surface, (50, 100))

        # Draw the Morse code translation result
        output_surface = small_font.render(morse_output, True, Blue)
        screen.blit(output_surface, (50, 200))

        # 4. Update the actual display
        pygame.display.flip()

        clock.tick(60)

    pygame.quit()  # Safely close the window when the loop ends


if __name__ == "__main__":
    main()
