import os

from modules.ui import show_header, show_menu, success, error

from modules.password_checker import password_strength_checker
from modules.hash_generator import hash_generator
from modules.port_scanner import port_scanner
from modules.file_integrity import file_integrity_monitor
from modules.log_analyzer import log_analyzer
from modules.ip_validator import ip_validator
from modules.report_generator import report_generator

def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


while True:

    clear_screen()

    show_header()
    show_menu()

    choice = input("\n👉 Enter your choice: ").strip()

    if choice == "1":
        clear_screen()
        show_header()
        password_strength_checker()

    elif choice == "2":
        clear_screen()
        show_header()
        hash_generator()

    elif choice == "3":
        clear_screen()
        show_header()
        port_scanner()

    elif choice == "4":
        clear_screen()
        show_header()
        log_analyzer()

    elif choice == "5":
        clear_screen()
        show_header()
        file_integrity_monitor()

    elif choice == "6":
        clear_screen()
        show_header()
        ip_validator()

    elif choice == "7":
        clear_screen()
        show_header()
        report_generator()

    elif choice == "0":
        clear_screen()
        success("Thank you for using Cyber Security Automation Suite.")
        break

    else:
        error("Invalid Choice!")
        input("\nPress Enter to continue...")