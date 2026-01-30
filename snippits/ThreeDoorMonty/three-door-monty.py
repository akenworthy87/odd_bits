"""
--------THREE DOOR MONTY--------
You're a contestant on a game show called 'THREE DOOR MONTY'.
The game is simple:
    * There are three doors
    * Behind one door is a car
    * The other two: goats
    * You get to pick a random door
    * Of the remain two doors, a door with a goat is removed
    * You have a choice of either switching or staying

Do you have a higher probability of winning if you switch or stay?
"""

from random import randrange, shuffle



vicCount_stayer = 0			            # victory counter for the stayer
vicCount_switcher = 0			        # victory counter for the switcher


for i in range(100):
    print()
    print("Loop Start: " + str(i+1))
    # what can be behind the door
    prizes = ['goat1', 'car', 'goat2']
    shuffle(prizes)

    # the doors - choose randomly from list, remove answer from list
    doorA = prizes.pop(randrange(0, (len(prizes))))
    doorB = prizes.pop(randrange(0, (len(prizes))))
    doorC = prizes.pop(randrange(0, (len(prizes))))

    doors = [doorA, doorB, doorC]
    print("Doors: " + str(doors))

    # Sticker chooses a random door
    sticker = doors.pop(randrange(0, (len(doors))))
    print("Sticker: " + sticker)

    # Eliminate an unpicked door that contained a goat
    while True:
        ind = randrange(0, (len(doors)))
        if (doors[ind] == 'goat1') or (doors[ind] == 'goat2'):
            eliminated = doors.pop(ind)
            break

    # What the choice would be if the contestant switched
    # quick sanity check
    if len(doors) != 1:
        print("Too many choices left, exiting")
        exit(999)
    switcher = doors.pop()
    print("Switcher: " + switcher)

    # Check who wins: the stayer or the switcher. Add 1 to relevant tally.
    # sanity check
    if(sticker == 'car') and (switcher == 'car'):
        print("There can only be one")
        exit(911)

    if sticker == 'car':
        vicCount_stayer += 1
    if switcher == 'car':
        vicCount_switcher += 1

print()
print("Sticker Wins: " + str(vicCount_stayer))
print("Switcher Wins: " + str(vicCount_switcher))
