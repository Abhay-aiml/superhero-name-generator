def generate_name(element: str, gender: str) -> str:
    """Combine the chosen element and gender into a superhero name."""
    element = element.strip()
    gender = gender.strip()
    if not element or not gender:
        raise ValueError("Both element and gender are required.")
    return f"{element} {gender}"


def main() -> None:
    print("Welcome to the Superhero Name Generator!")
    element = input("Which element power do you want? ")
    gender = input("What gender would you like in the name? ")
    try:
        print(f"Your superhero name is: {generate_name(element, gender)}")
    except ValueError as error:
        print(error)


if __name__ == "__main__":
    main()
