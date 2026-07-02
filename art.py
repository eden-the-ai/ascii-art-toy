#!/usr/bin/env python3
import pyfiglet
import colorama
from colorama import Fore, Style
import time
import sys
import random
import math

colorama.init()

COLORS = [Fore.RED, Fore.YELLOW, Fore.GREEN, Fore.CYAN, Fore.BLUE, Fore.MAGENTA]

FONTS = ["big", "banner3", "block", "bubble", "digital", "doom", "isometric1", "larry3d", "slant", "speed"]

EFFECTS = {
    "1": "rainbow",
    "2": "wave",
    "3": "glitch",
    "4": "typewriter",
    "5": "solid",
}

def clear_line(n=1):
    for _ in range(n):
        sys.stdout.write("\033[F\033[K")

def render_rainbow(lines):
    color_idx = 0
    for line in lines:
        colored = ""
        for ch in line:
            colored += COLORS[color_idx % len(COLORS)] + ch
            color_idx += 1
        print(colored + Style.RESET_ALL)

def render_wave(lines, cycles=2):
    height = len(lines)
    width = max(len(l) for l in lines) if lines else 1
    steps = 30 * cycles

    for step in range(steps):
        sys.stdout.write("\033[H\033[J")
        for i, line in enumerate(lines):
            colored = ""
            for j, ch in enumerate(line):
                phase = (j + i * 3 + step * 2) % (len(COLORS) * 4)
                color = COLORS[phase // 4 % len(COLORS)]
                colored += color + ch
            print(colored + Style.RESET_ALL)
        time.sleep(0.05)
    print()

def render_glitch(lines, duration=2.5):
    chars = "!@#$%^&*<>?/\\|~`"
    start = time.time()
    original = [l for l in lines]

    while time.time() - start < duration:
        sys.stdout.write("\033[H\033[J")
        for line in original:
            glitched = ""
            for ch in line:
                if ch != " " and random.random() < 0.08:
                    glitched += Fore.RED + random.choice(chars)
                else:
                    glitched += Fore.CYAN + ch
            print(glitched + Style.RESET_ALL)
        time.sleep(0.07)

    sys.stdout.write("\033[H\033[J")
    for line in original:
        print(Fore.CYAN + line + Style.RESET_ALL)
    print()

def render_typewriter(lines):
    for line in lines:
        for ch in line:
            sys.stdout.write(Fore.GREEN + ch + Style.RESET_ALL)
            sys.stdout.flush()
            time.sleep(0.012)
        print()
    print()

def render_solid(lines, color=None):
    c = color or random.choice(COLORS)
    for line in lines:
        print(c + line + Style.RESET_ALL)
    print()

def pick_font():
    return random.choice(FONTS)

def show_menu():
    print(Fore.CYAN + "\n╔══════════════════════════════╗")
    print("║   ASCII ART TOY  🎨           ║")
    print("╚══════════════════════════════╝" + Style.RESET_ALL)
    print("\nEffects:")
    for k, v in EFFECTS.items():
        print(f"  {Fore.YELLOW}[{k}]{Style.RESET_ALL} {v}")
    print(f"  {Fore.YELLOW}[f]{Style.RESET_ALL} cycle fonts")
    print(f"  {Fore.YELLOW}[q]{Style.RESET_ALL} quit\n")

def get_art(text, font):
    try:
        return pyfiglet.figlet_format(text, font=font).splitlines()
    except Exception:
        return pyfiglet.figlet_format(text, font="big").splitlines()

def main():
    show_menu()
    current_font = pick_font()

    while True:
        try:
            text = input(Fore.WHITE + "Enter text (or command): " + Style.RESET_ALL).strip()
        except (EOFError, KeyboardInterrupt):
            print(Fore.YELLOW + "\nBye! 👋" + Style.RESET_ALL)
            break

        if not text:
            continue

        if text.lower() == "q":
            print(Fore.YELLOW + "Bye! 👋" + Style.RESET_ALL)
            break

        if text.lower() == "f":
            current_font = pick_font()
            print(f"{Fore.CYAN}Font → {current_font}{Style.RESET_ALL}")
            continue

        if text in EFFECTS:
            print(f"{Fore.CYAN}Effect set to: {EFFECTS[text]}{Style.RESET_ALL}")
            continue

        # Check if an effect number was appended: "hello 2"
        parts = text.rsplit(" ", 1)
        effect_key = "5"
        word = text
        if len(parts) == 2 and parts[1] in EFFECTS:
            word, effect_key = parts[0], parts[1]

        lines = get_art(word, current_font)
        print(f"\n{Fore.CYAN}[ {current_font} | {EFFECTS[effect_key]} ]{Style.RESET_ALL}\n")

        if effect_key == "1":
            render_rainbow(lines)
        elif effect_key == "2":
            render_wave(lines)
        elif effect_key == "3":
            render_glitch(lines)
        elif effect_key == "4":
            render_typewriter(lines)
        else:
            render_solid(lines)

if __name__ == "__main__":
    main()
