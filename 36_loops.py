#for x in range(11):
#    print(x)

#for x in range (5, 10):
#    print(x)

#for x in range (0, 10, 2):
#    print(x)

"""my_players = ["player0", "player1", "player3", "player4", "player5"]
for x in range(5):
    print("Player " + str(x + 1) + ": " + my_players[x])"""

"""my_players = ["player0", "player2", "player3", "player4"]
for x in range(4):
    if x > 1:
        break
    print("Player " + str(x + 1) + ": " + my_players[x])
print("End of roster")"""

my_players = ["player0", "player1", "player2", "player3"]
for x in range(4):
    if x == 2:
        continue
    print("Player " + str(x + 1) + ": " + my_players[x])
print("End of roster")