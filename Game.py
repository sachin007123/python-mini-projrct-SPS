#SPS Game 

import random
import winsound

print("Welcome to SPS game")
print("Choose stone / paper / scissor")
print("Type exit")

choices = ["stone", "paper", "scissor"]

#player choice get pannum
while True:
    player = input("Your choice: ").lower()

    if player == "exit":
        break

    if player not in choices:
        print("Invalid choice")
        continue
   #coputer kku random choice section kukkanum
    computer = random.choice(choices)
    print("Computer choice:", computer)

    if player == computer:
        print("Tie!")

    elif (
        (player == "stone" and computer == "scissor") or
        (player == "paper" and computer == "stone") or
        (player == "scissor" and computer == "paper")
    ):
        print("Vazthukkal... You Win!")
        winsound.PlaySound(r"C:\python\Sounds\rajini_valthukal.wav", winsound.SND_FILENAME)

    else:
        print("Faaa... You Lost!")
        winsound.PlaySound(r"C:\python\Sounds\Fhaaa.wav", winsound.SND_FILENAME)
        