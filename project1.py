import random


ELEMENTS = ("Fire", "Ice", "Earth", "Storm", "Shadow", "Light", "Water", "Wind")


def suggest_element() -> str:
    """Pick an element for a superhero who needs inspiration."""
    return random.choice(ELEMENTS)


def generate_name(element: str, gender: str) -> str:
    """Combine the chosen element and gender into a superhero name."""
    element = element.strip()
    gender = gender.strip()
    if not element or not gender:
        raise ValueError("Both element and gender are required.")
    return f"{element} {gender}"


def main() -> None:
    print("Welcome to the Superhero Name Generator!")
    element = input("Which element power do you want? (Enter for a suggestion) ")
    if not element.strip():
        element = suggest_element()
        print(f"Suggested element: {element}")
    gender = input("What gender would you like in the name? ")
    try:
        print(f"Your superhero name is: {generate_name(element, gender)}")
    except ValueError as error:
        print(error)


if __name__ == "__main__":
    main()
