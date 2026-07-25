"""
Author: Abdulsalam Akorede

Purpose: Create a text-based adventure game where the player makes decisions that
affect the outcome. This helps practice nested if statements, user input handling,
and string comparison.

Creativity: Added multiple levels of choices, a hidden "TREASURE" option, and
special messages for incorrect inputs to make the game more interactive and fun.
"""

print("Welcome to the Adventure Game!")
print("Your choices will determine your fate. Choose wisely!\n")

# First scenario: the player finds two items
choice1 = input("You are in a dark cave and see a TORCH and a SWORD. Which one do you pick up? ").lower()

if choice1 == "torch":
    print("\nYou pick up the torch. The cave is dimly lit and you notice two paths: LEFT or RIGHT.")
    choice2 = input("Do you go LEFT or RIGHT? ").lower()
    
    if choice2 == "left":
        print("\nYou walk left and find a sleeping dragon. Do you APPROACH it quietly or RUN away?")
        choice3 = input("Type APPROACH or RUN: ").lower()
        if choice3 == "approach":
            print("\nThe dragon wakes up and stares at you, but surprisingly, it nods and lets you pass. You find a hidden treasure! You win!")
        elif choice3 == "run":
            print("\nYou run away safely, but you miss the hidden treasure. Game over.")
        else:
            print("\nInvalid choice. The dragon notices your hesitation and you are forced to leave the cave. Game over.")
    
    elif choice2 == "right":
        print("\nYou walk right and fall into a deep pit. You cannot escape. Game over.")
    
    else:
        print("\nInvalid choice. Confused, you wander in the cave until you get lost. Game over.")

elif choice1 == "sword":
    print("\nYou pick up the sword. Suddenly, a wild goblin appears. Do you FIGHT it or HIDE?")
    choice2 = input("Type FIGHT or HIDE: ").lower()
    
    if choice2 == "fight":
        print("\nYou bravely fight the goblin and defeat it. Ahead, you see three doors: RED, BLUE, or GREEN.")
        choice3 = input("Which door do you choose? ").lower()
        if choice3 == "red":
            print("\nThe red door leads to a room full of gold! You are rich! You win!")
        elif choice3 == "blue":
            print("\nThe blue door has a trap and you fall into spikes. Game over.")
        elif choice3 == "green":
            print("\nThe green door leads to a peaceful garden. You rest here forever. Game over.")
        else:
            print("\nInvalid choice. The doors vanish and you are trapped forever. Game over.")
    
    elif choice2 == "hide":
        print("\nYou hide behind a rock, but the goblin finds you anyway. Game over.")
    
    else:
        print("\nInvalid choice. The goblin attacks while you hesitate. Game over.")

# Hidden option for fun creativity
elif choice1 == "treasure":
    print("\nYou found the hidden secret TREASURE immediately! You win instantly! Congratulations!")

else:
    print("\nInvalid choice. You hesitate too long, and the cave collapses. Game over.")

print("\nThank you for playing the Adventure Game!")
