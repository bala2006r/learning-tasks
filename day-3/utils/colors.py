from colorama import Fore, Style


def success(message):
    print(Fore.GREEN + message + Style.RESET_ALL)


def error(message):
    print(Fore.RED + message + Style.RESET_ALL)