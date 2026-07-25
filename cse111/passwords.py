# Author: Abdulsalam Akorede
# Purpose: Password Strength
# Creativity: Added a feature that gives users personalized advice
# on how to improve weak passwords after checking their password.

# CONSTANTS (Character Lists)

LOWER = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n",
         "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]

UPPER = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N",
         "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"]

DIGITS = ["0","1","2","3","4","5","6","7","8","9"]

SPECIAL = ["!", "@", "#", "$", "%", "^", "&", "*", "(", ")", "-", "_", "=", "+",
           "[", "]", "{", "}", "|", ";", ":", "'", "\"", ",", ".", "<", ">", "?",
           "/", "\\", "`", "~"]


# FUNCTION DEFINITIONS

def word_in_file(word, filename, case_sensitive=False):
    """
    Checks if a word exists in a file.
    Returns True or False.
    """
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            current_word = line.strip()

            if case_sensitive:
                if word == current_word:
                    return True
            else:
                if word.lower() == current_word.lower():
                    return True

    return False



def word_has_character(word, character_list):
    """
    Checks if any character in word exists in character_list.
    Returns True or False.
    """
    for character in word:
        if character in character_list:
            return True
    return False 


def word_complexity(word):
    """
    Calculates complexity score (0–4).
    """
    complexity = 0

    if word_has_character(word, LOWER):
        complexity += 1

    if word_has_character(word, UPPER):
        complexity += 1

    if word_has_character(word, DIGITS):
        complexity += 1

    if word_has_character(word, SPECIAL):
        complexity += 1

    return complexity



def password_strength(password, min_length=10, strong_length=16):
    """
    Determines password strength (0–5) and prints messages.
    """
    if word_in_file(password, "wordlist.txt", False):
        print("Password is a dictionary word and is not secure.")
        return 0

    if word_in_file(password, "toppasswords.txt", True):
        print("Password is a commonly used password and is not secure.")
        return 0

    if len(password) < min_length:
        print("Password is too short and is not secure.")
        return 1

    if len(password) >= strong_length:
        print("Password is long, length trumps complexity this is a good password.")
        return 5

    complexity = word_complexity(password)
    strength = 1 + complexity

    return strength

def password_advice(strength):
    """
    Extra feature:
    Gives advice based on password strength.
    """
    if strength <= 2:
        print("Advice: Add uppercase letters, numbers, and symbols.")
    elif strength == 3 or strength == 4:
        print("Advice: Good password, but adding more length makes it stronger.")
    else:
        print("Excellent password choice!")


def main():
    """
    Main program loop for user input.
    """
    while True:
        password = input("Enter a password to test (or q to quit): ")

        if password.lower() == "q":
            print("Goodbye.")
            break

        strength = password_strength(password)
        print(f"Password strength: {strength} out of 5")

        password_advice(strength)



# PROGRAM ENTRY POINT

if __name__ == "__main__":
    main()