#!/usr/bin/env python3
import socket
import threading
import sys

# --- ANSI COLOR CODES ---
YELLOW = "\033[93m"
GREEN = "\033[92m"
BLUE = "\033[94m"
RESET = "\033[0m"
BOLD = "\033[1m"
RED = "\033[91m"
CYAN = "\033[96m"
MAGENTA = "\033[95m"

# --- CHALLENGE DATA ---
GATES = [
    {
        "name": "Gate 1: The Polarity Gate",
        "prompt": "The first gate presents a 16-bit stellar map, encoded as 0xB6C3. To pass, you must invert its polarity. Where a star shines, let it go dark; where there is darkness, ignite a new light. Present the resulting map as a 4-digit hexadecimal value.",
        "hint": "Every light must cast a shadow, every shadow must yield to light.",
        "answer": "493C"
    },
    {
        "name": "Gate 2: The Echo Gate",
        "prompt": "Two cosmic echoes are received from the dawn of time: 0xDEAD and 0xBEEF. They are imperfect reflections of each other. Find the pattern of their interference—the true symmetric difference between them—and provide the resulting 4-digit hexadecimal key.",
        "hint": "Where signals differ, a truth emerges. Where they align, there is only silence.",
        "answer": "6042"
    },
    {
        "name": "Gate 3: The Nebula Gate",
        "prompt": "Before you lies a celestial nebula, its form described by the hexadecimal code 0xF0F0. The gate will only open if you can state precisely how many stars burn brightly within this formation. Provide the answer as a single decimal number.",
        "hint": "Count only those that are truly alight, the ones that hold the value of truth.",
        "answer": "8"
    },
    {
        "name": "Gate 4: The Void Shift Gate",
        "prompt": "You must propel a critical signal, 0x1337, through the void. The journey will amplify its essence eightfold. Provide the hexadecimal value of the signal as it arrives at its destination.",
        "hint": "To travel faster than light, one must leave the past behind, three times over.",
        "answer": "99B8"
    },
    {
        "name": "Gate 5: The Celestial Filter Gate",
        "prompt": "A raw data stream from a dying star reads 0xABCD. You must view it through the Celestial Filter, which has a pattern of 0x0F0F. Only the light that passes through both will reveal the path. What is the resulting pattern?",
        "hint": "Only where both the stream and the filter allow light to pass, will you see the final truth.",
        "answer": "0B0D"
    },
    {
        "name": "Gate 6: The Galactic Rotation Gate",
        "prompt": "The lock on this gate is a galactic core, represented by 0xABCD. To unlock it, you must perform a full rotation, moving its northern quadrant to the west. The cosmos is a circle; nothing can be lost. Provide the new alignment.",
        "hint": "What is lost from the heavens on one side must reappear on the other. A 4-bit journey across the sky.",
        "answer": "BCDA"
    },
    {
        "name": "Gate 7: THE Lock",
        "prompt": "The six keys you have forged must now become one. You stand before the final lock. It requires you to merge the energies of all six of your previous hexadecimal solutions into a single, final key. Combine them all to achieve ignition.",
        "hint": "Find the cosmic resonance, the final symmetric difference between all the keys you hold, to unlock the ultimate gate.",
        "answer": "EDA7" # 0x493C ^ 0x6042 ^ 8 ^ 0x99B8 ^ 0x0B0D ^ 0xBCDA
    }
]

class ClientThread(threading.Thread):
    def __init__(self, conn, ip, port):
        threading.Thread.__init__(self)
        self.conn = conn
        self.ip = ip
        self.port = port
        self.current_gate = 0
        self.solved_answers = []
        print(f"[+] New connection from {ip}:{port}")

    def send(self, message, newline=True):
        if newline:
            message += "\r\n"
        self.conn.send(message.encode('utf-8'))

    def recv(self):
        return self.conn.recv(1024).decode('utf-8').strip()

    def display_gate(self):
        gate = GATES[self.current_gate]
        self.send(f"\n{CYAN}{BOLD}{'='*70}{RESET}")
        self.send(f"{YELLOW}{BOLD}{gate['name']}{RESET}")
        self.send(f"{CYAN}{BOLD}{'-'*70}{RESET}")
        self.send(f"{MAGENTA}{gate['prompt']}{RESET}")
        self.send("\nUse 'solve <answer>', 'hint', or 'status'.")

    def run(self):
        self.send(f"{BOLD}You have reclaimed the bridge, but the ship's heart remains dormant.{RESET}")
        self.send("Seven trials of pure logic, written in the native tongue of the cosmos - the language of light and void.\nTo awaken the drive, you must prove your mastery over these fundamental patterns.")
        self.send("Your final test begins now.")

        while self.current_gate < len(GATES):
            self.display_gate()
            self.send("> ", newline=False)

            try:
                cmd = self.recv().strip()
                if not cmd: continue

                if cmd.lower() == "hint":
                    self.send(f"{BLUE}A whisper from the cosmos: {GATES[self.current_gate]['hint']}{RESET}")
                elif cmd.lower() == "status":
                    self.send(f"\n{BOLD}--- Gate Status ---{RESET}")
                    self.send(f"You stand before Gate {self.current_gate + 1} of {len(GATES)}.")
                    if self.solved_answers:
                        self.send("Keys Forged:")
                        for i, ans in enumerate(self.solved_answers):
                            self.send(f"  Gate {i+1} Key: {GREEN}{ans}{RESET}")
                    else:
                        self.send("No keys forged yet.")
                elif cmd.lower().startswith("solve "):
                    user_answer = cmd.split(" ", 1)[1].upper().replace("0X", "")
                    correct_answer = GATES[self.current_gate]['answer'].upper().replace("0X", "")

                    if user_answer == correct_answer:
                        self.send(f"\n{GREEN}{BOLD}The pattern aligns. Gate {self.current_gate + 1} dissolves before you.{RESET}")
                        self.solved_answers.append(GATES[self.current_gate]['answer'])
                        self.current_gate += 1
                    else:
                        self.send(f"{RED}The pattern is dissonant. The gate remains sealed.{RESET}")
                else:
                    self.send(f"{RED}Your command echoes into the void, unheard. (Use 'solve', 'hint', or 'status'){RESET}")

            except Exception as e:
                print(f"[!] Error with client {self.ip}:{self.port}: {e}")
                break

        if self.current_gate == len(GATES):
            self.send("\n" + "*"*70)
            self.send(f"{GREEN}{BOLD}THE LOCK IS OPEN. IGNITION ACHIEVED!{RESET}")
            self.send("A wave of pure energy flows from the core, the ship humming with life.")
            self.send(f"\n{YELLOW}Th3_UN1V3R5E_15_WR1TT3N_1N_B1N4RY{RESET}")
            self.send("*"*70)

        self.conn.close()
        print(f"[-] Connection closed for {self.ip}:{self.port}")

def main():
    if len(sys.argv) != 3:
        print(f"Usage: {sys.argv[0]} <host> <port>")
        sys.exit(1)
    host, port = sys.argv[1], int(sys.argv[2])

    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind((host, port))
    s.listen(5)
    print(f"[*] Gates server listening on {host}:{port}")

    while True:
        conn, addr = s.accept()
        new_thread = ClientThread(conn, addr[0], addr[1])
        new_thread.start()

if __name__ == '__main__':
    main()