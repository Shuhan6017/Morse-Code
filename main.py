import asyncio
import pygame
from bidict import bidict

pygame.init()

code = bidict(
    {"A": ".-", "B": "-...", "C": "-.-.", "D": "-..", "E": ".", "F": "..-.", "G": "--.", "H": "....", "I": "..",
     "J": ".---", "K": "-.-", "L": ".-..", "M": "--", "N": "-.", "O": "---", "P": ".--.", "Q": "--.-",
     "R": ".-.", "S": "...", "T": "-", "U": "..-", "V": "...-", "W": ".--", "X": "-..-", "Y": "-.--",
     "Z": "--..", "1": ".----", "2": "..---", "3": "...--", "4": "....-", "5": "......", "6": "-....",
     "7": "--...", "8": "---..", "9": "----.", "0": "-----", " ": "/"
     })

morse_code_as_key = code.inverse

pygame.mixer.init()
try:
    # PYGBAG RULE: Audio must be .ogg format!
    pygame.mixer.music.load("500hz.ogg")
except pygame.error:
    print("Warning! the Audio isn't working")

speed_base = 0.5

WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Morse Code Translator")

font = pygame.font.Font(None, 48)
small_font = pygame.font.Font(None, 32)

Black = (0, 0, 0)
Blue = (0, 0, 255)
White = (255, 255, 255)


# --- ASYNC AUDIO FUNCTIONS ---
# We use 'await asyncio.sleep()' instead of 'time.sleep()' for the web
async def play_long_sound():
    pygame.mixer.music.play()
    await asyncio.sleep(speed_base)
    pygame.mixer.music.stop()
    await asyncio.sleep(speed_base)


async def play_short_sound():
    pygame.mixer.music.play()
    await asyncio.sleep(speed_base / 3)
    pygame.mixer.music.stop()
    await asyncio.sleep(speed_base)


async def play_morse_sequence(text):
    for char in text.upper():
        if char in code:
            for symbol in code[char]:
                if symbol == "-":
                    await play_long_sound()
                elif symbol == ".":
                    await play_short_sound()
                elif symbol == "/":
                    await asyncio.sleep(speed_base * 3)
            await asyncio.sleep(speed_base * 3)


# --- MAIN ASYNC LOOP ---
async def main():
    running = True
    user_text = ""
    morse_output = ""
    clock = pygame.time.Clock()

    while running:
        screen.fill(White)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    morse_output = ""
                    for char in user_text.upper():
                        if char in code:
                            morse_output += code[char] + " "

                    # Launch the audio as an async background task (No threading required!)
                    asyncio.create_task(play_morse_sequence(user_text))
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

        output_surface = small_font.render(morse_output, True, Blue)
        screen.blit(output_surface, (50, 200))

        pygame.display.flip()

        clock.tick(60)
        await asyncio.sleep(0)  # PYGBAG RULE: Gives the web browser a moment to breathe

    pygame.quit()


# PYGBAG RULE: Launch the main function using asyncio
if __name__ == "__main__":
    asyncio.run(main())
