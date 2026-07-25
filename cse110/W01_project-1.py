"""
Author: Abdulsalam Akorede

Purpose: Practice collecting user input and formatting a story using strings.

Creativity: Added a short loading message before displaying the story to improve 
user experience and make the program feel more interactive.
"""

print("Please enter the following: ")
print()

adjective = input("adjective: ")
animal = input("animal: ")
verb = input("verb: ")
exclamation = input("exclamation: ")
verb_1 = input("verb: ")
verb_2 = input("verb: ")

# Creativity: Display a loading message before showing the story
print(f"\n ---------- Kindly wait your story is being generated----------")
print()

print("Your story is: ")
print()


print(
f"""The other day, I was really in trouble. It all started when I saw a very
{adjective} {animal} {verb} down the hallway. "{exclamation.capitalize()}!" I yelled. But all
I could think to do was to {verb_1} over and over. Miraculously,
that caused it to stop, but not before it tried to {verb_2}
right in front of my family.""")
