import random
from colorama import Fore,init

init(autoreset=True)

destinations = {
    "beaches": ["Goa","Maldives","Bali"],
    "mountains": ["Manali","Shimla","Leh"],
    "cities": ["paris","New York","Tokyo"]
}

def normalize_input(text):
    return text.strip().lower()

def show_help():
    print(Fore.CYAN + "TravelBot: You can choose beaches,mountains, or cities.")

def recommend():
    print(Fore.CYAN + "TravelBot: Beaches,mountains, or cities?")
    preference = input(Fore.YELLOW + "You:")
    preference = normalize_input(preference)

    if preference in destinations:

        suggestion = random.choice(destinations[preference])
        print(Fore.GREEN + f"TravelBot: How about {suggestion}?")

        print(Fore.CYAN + "TravelBot: Do you like it? (yes/no)")
        answer = input(Fore.YELLOW + "You:").lower()

        if answer == "yes":
            print(Fore.GREEN + f"TravelBot: Awesome! Enjoy{suggestion}!")

        elif answer == "no":
            print(Fore.RED + "TravelBot: I'll suggest again.")
            recommend()

        else:
            print(Fore.RED + "TravelBot: I'll suggest again.")
            recommend()

    else:
        print(Fore.RED + "TravelBot : Sorry, I dnt have that type of destination.")
        show_help()
    
recommend()

