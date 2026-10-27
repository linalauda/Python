print(" Enter your name: ")
player_name = input()
print("is the play already started? enter 'y' for yes and 'n' for no. ")
player_starter = input()
print("the player answer is: ")
print(player_name)
if player_starter == "y":
    print("(player started)")
elif player_starter == "n":
    print("(player not started)")
else:
    print("Bitte nur 'y' oder 'n' eingeben.")

    print("(starter)")