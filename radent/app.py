from .ui import clear, banner, menu_choice, pause, heading, GREEN, RESET
from . import ai_prompt, tiktok, automation, website, utilities

def main():
    while True:
        clear()
        banner()
        choice = menu_choice()
        if choice == "1":
            ai_prompt.run()
        elif choice == "2":
            tiktok.run()
        elif choice == "3":
            automation.run()
        elif choice == "4":
            website.run()
        elif choice == "5":
            utilities.run()
        elif choice == "0":
            print(f"{GREEN}Terima kasih telah menggunakan RADENT MULTI TOOLS!{RESET}")
            break
        else:
            print("Pilihan tidak tersedia.")
        pause()
