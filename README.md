# Superhero Name Generator

A small Python command-line project that combines an element power and a gender label into a superhero name.

## Run locally

You need Python 3. Clone or download this repository, then run:

```bash
python project1.py
```

Enter an element and a gender label when prompted. Press Enter at the element prompt for a random suggestion. Leading and trailing spaces are removed, and the gender label must be nonempty.

## Example

```text
Welcome to the Superhero Name Generator!
Which element power do you want? Fire
What gender would you like in the name? Woman
Your superhero name is: Fire Woman
```

The `generate_name(element, gender)` function can also be imported from `project1`. It raises `ValueError` if either input is blank.

## Tests

Run the test suite with `python -m unittest`. The `suggest_element()` function returns a random value from `ELEMENTS`.
