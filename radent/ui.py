import os
import shutil

NEON = "\033[96m"
PURPLE = "\033[95m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
WHITE = "\033[97m"
DIM = "\033[2m"
RESET = "\033[0m"

def clear():
    os.system("clear" if os.name != "nt" else "cls")

def banner():
    print(f"""{NEON}
╔══════════════════════════════════════════════════════════════╗
║  {PURPLE}██████╗  █████╗ ██████╗ ███████╗███╗   ██╗████████╗{NEON}  ║
║  {PURPLE}██╔══██╗██╔══██╗██╔══██╗██╔════╝████╗  ██║╚══██╔══╝{NEON}  ║
║  {PURPLE}██████╔╝███████║██║  ██║█████╗  ██╔██╗ ██║   ██║   {NEON}  ║
║  {PURPLE}██╔══██╗██╔══██║██║  ██║██╔══╝  ██║╚██╗██║   ██║   {NEON}  ║
║  {PURPLE}██║  ██║██║  ██║██████╔╝███████╗██║ ╚████║   ██║   {NEON}  ║
║  {PURPLE}╚═╝  ╚═╝╚═╝  ╚═╝╚═════╝ ╚══════╝╚═╝  ╚═══╝   ╚═╝   {NEON}  ║
║                 {WHITE}M U L T I   T O O L S{NEON}                      ║
║                    {GREEN}TERMUX • PYTHON{NEON}                         ║
╚══════════════════════════════════════════════════════════════╝{RESET}""")

def pause():
    input(f"\n{DIM}Tekan Enter untuk kembali ke menu...{RESET}")

def heading(text):
    print(f"\n{PURPLE}◆ {text}{RESET}")
    print(f"{DIM}{'─' * min(58, len(text) + 5)}{RESET}")

def ask(prompt, default=""):
    suffix = f" [{default}]" if default else ""
    value = input(f"{NEON}{prompt}{suffix}: {RESET}").strip()
    return value or default

def menu_choice():
    print(f"""
{GREEN}[01]{WHITE} AI Prompt Generator
{GREEN}[02]{WHITE} TikTok Content Tools
{GREEN}[03]{WHITE} Local Automation
{GREEN}[04]{WHITE} Website Checker
{GREEN}[05]{WHITE} Multi Tools / Utilities
{RED}[00]{WHITE} Keluar
""")
    return input(f"{YELLOW}RADENT >> {RESET}").strip()
