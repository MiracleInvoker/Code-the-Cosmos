#!/usr/bin/env python3
import socket
import threading
import base64
import sys

# --- ANSI COLOR CODES ---
YELLOW = "\033[93m"
GREEN = "\033[92m"
BLUE = "\033[94m"
RESET = "\033[0m"
BOLD = "\033[1m"
RED = "\033[91m"

# --- ORION CONSTELLATION ASCII ART ---
ORION_MAP = r"""
                     %BETELGEUSE%                                        
                                     %BELLATRIX%                  



                               %MINTAKA%
                            %ALNILAM%
                         %ALNITAK%                 



                                     %RIGEL%
                    %SAIPH%                  
"""

# --- STAR DATA & CRYPTOGRAPHIC CHALLENGES ---
STARS = {
    "rigel": {
        "name": "Rigel", "magnitude": 0.13, "plain_text": "NIGHT", "cipher_text": "MRTSG",
        "cipher_type": "Atbash Cipher", "hint": "An ancient Hebrew cipher, a simple reflection of the alphabet. A becomes Z, B becomes Y...",
        "letter": "β"
    },
    "betelgeuse": {
        "name": "Betelgeuse", "magnitude": 0.50, "plain_text": "GOOD", "cipher_text": "RZZO",
        "cipher_type": "Caesar Cipher", "hint": "The Roman general's favorite. The key is hidden in my designation.",
        "letter": "α"
    },
    "bellatrix": {
        "name": "bellatrix", "magnitude": 1.64, "plain_text": "THAT", "cipher_text": "Ni0tOA==",
        "cipher_type": "XOR Cipher", "hint": "My name is the key. We dance a binary tango, an exclusive operation. The result is encoded in Base64.",
        "letter": "γ"
    },
    "alnilam": {
        "name": "Alnilam", "magnitude": 1.69, "plain_text": "INTO", "cipher_text": "ICGG",
        "cipher_type": "Vigenère Cipher", "hint": "A polyalphabetic cipher that uses a keyword to shift the letters. My own name will guide your path.",
        "letter": "ε"
    },
    "alnitak": {
        "name": "Alnitak", "magnitude": 1.77, "plain_text": "GENTLE", "cipher_text": """
* * *   * * *   * * *     *     *       * * *
    *   *   *   * * *       *   * *     *   *
    *   * * *   * * *     *     * * *   * * *""",
        "cipher_type": "Pigpen Cipher", "hint": "A simple geometric code, favored by Masons and children. Look to the lines and dots to find the letters.",
        "letter": "ζ"
    },
    "saiph": {
        "name": "Saiph", "magnitude": 2.09, "plain_text": "GO", "cipher_text": "--. ---",
        "cipher_type": "Morse Code", "hint": "An old Earth communication method of dots and dashes, light and silence.",
        "letter": "κ"
    },
    "mintaka": {
        "name": "Mintaka", "magnitude": 2.23, "plain_text": "DONT", "cipher_text": "14 34 33 44",
        "cipher_type": "Polybius Square Cipher", "hint": "I am a grid, 5 by 5, where letters are found by row and column. I and J share a space.",
        "letter": "δ"
    },
}

class ClientThread(threading.Thread):
    def __init__(self, conn, ip, port):
        threading.Thread.__init__(self)
        self.conn = conn
        self.ip = ip
        self.port = port
        self.current_star = "alnilam"
        self.solved_words = {}
        print(f"[+] New connection from {ip}:{port}")

    def send(self, message, newline=True):
        if newline:
            message += "\r\n"
        self.conn.send(message.encode('utf-8'))

    def recv(self):
        return self.conn.recv(1024).decode('utf-8').strip()

    def draw_map(self):
        temp_map = ORION_MAP
        for star_name, data in STARS.items():
            placeholder = f"%{star_name.upper()}%"
            
            if self.current_star and star_name == self.current_star:
                display_text = f"★"
                color = GREEN
            else:
                display_text = STARS[star_name]['letter']
                color = YELLOW

            padded_text = f"{display_text:<{len(placeholder)}}"
            final_symbol = f"{color}{BOLD}{padded_text}{RESET}"
            temp_map = temp_map.replace(placeholder, final_symbol)
            
        self.send(temp_map, newline=False)


    def display_challenge(self):
        if not self.current_star: return
        star = STARS[self.current_star]
        self.send(f"\n{'-'*60}")
        self.send(f"You are focused on {GREEN}{BOLD}{star['name']}{RESET}.")
        if star['name'] in self.solved_words:
             self.send(f"You have already decrypted the fragment from this star: {BLUE}{self.solved_words[star['name']]}{RESET}")
        else:
            self.send(f"Encrypted Fragment: {RED}{star['cipher_text']}{RESET}")
            self.send(f"Enter the decrypted word to solve, or type 'hint' for a clue.")
        self.send(f"{'-'*60}")

    def run(self):
        self.send(f"{BOLD}Welcome, Rescuer.{RESET}")
        self.send("A Scale of Light Unmasks the Sequence.")
        self.send("Use 'goto <starname>' to navigate.")
        self.send("Use 'hint' for a clue on your current star, 'map' to view the constellation.")
        self.send("")
        self.draw_map()
        self.display_challenge()
        self.send("\n> ", newline=False)

        while True:
            try:
                cmd = self.recv().lower()
                if not cmd: continue

                if cmd.startswith("goto "):
                    target_star = cmd.split(" ", 1)[1]
                    if target_star in STARS:
                        self.current_star = target_star
                        self.draw_map()
                        self.display_challenge()
                    else:
                        self.send(f"'{target_star}' is not a recognized star in this system.")
                elif cmd == "hint":
                    if self.current_star:
                        self.send(f"{BLUE}{STARS[self.current_star]['hint']}{RESET}")
                    else:
                        self.send("You must 'goto' a star before asking for a hint.")
                elif cmd == "map":
                    self.draw_map()
                elif cmd == "exit":
                    break
                else: 
                    answer = cmd.replace("solve ", "")
                    if not self.current_star:
                        self.send("You must 'goto' a star before attempting to solve its puzzle.")
                    elif STARS[self.current_star]['name'] in self.solved_words:
                        self.send("You have already solved this star.")
                    elif answer.upper() == STARS[self.current_star]['plain_text']:
                        star_name = STARS[self.current_star]['name']
                        plain_text = STARS[self.current_star]['plain_text']
                        self.solved_words[star_name] = plain_text
                        self.send(f"{GREEN}Correct! You've decrypted the fragment '{plain_text}'.{RESET}")
                        self.send(f"You have {len(self.solved_words)} of 7 fragments.")
                        if len(self.solved_words) == 7:
                            break
                    else:
                        self.send(f"{RED}Incorrect. Try again.{RESET}")
                self.send("\n> ", newline=False)
            except Exception as e:
                print(f"[!] Error with client {self.ip}:{self.port}: {e}")
                break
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
    print(f"[*] Orion Server listening on {host}:{port}")
    while True:
        conn, addr = s.accept()
        new_thread = ClientThread(conn, addr[0], addr[1])
        new_thread.start()

if __name__ == '__main__':
    main()