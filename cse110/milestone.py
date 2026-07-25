"""
Author: Abdulsalam Akorede

Purpose: Milestone version of a text-based adventure game to practice nested 
if statements and user input handling.

Creativity: Added a small suspense message after the first choice to make the game 
feel more interactive.
"""

print("Welcome to the Adventure Game!")
print("Your choices will determine your fate. Choose wisely!\n")

# First scenario: pick an item
choice1 = input("You are in a dark cave and see a TORCH and a SWORD. Which one do you pick up? ").lower()

if choice1 == "torch":
    print("\nYou picked up the torch. The cave is now dimly lit, and you feel a bit safer.")
elif choice1 == "sword":
    print("\nYou picked up the sword. You feel ready to face any danger ahead.")
else:
    print("\nInvalid choice. You hesitate too long, and the cave seems to get darker. Be careful!")

print("\nMilestone complete: first question handled with possible choices and follow-up responses.")
