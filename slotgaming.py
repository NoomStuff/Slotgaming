import random
import math
import time

playing = True

startingMoney = 1000
spinCost = 100
jackpotMultiplier = 10

timesPlayed = 0
jackpotsHit = 0
commandsUsed = 0
moneyTotal = startingMoney

moneyEarned = 0

moneyEarnedTotal = 0
moneyLostTotal = 0

noAnswers = ["no", "n", "nope", "nah", "never", "nuh", "nop", "not", "leave", "exit", "depart", "dip", "out", "wont", "refuse", "close", "end", "stop", "halt"]
scoreList = [0, 15, 50, 200, 1000]
emojiList = ["😈", "🍒", "🍊", "🍌", "🍈"]

def clear_all():
    print("\033[H\033[J", end="")
    print("\033[1A", end="\r")

def clear_slots():
    print("\033[H\033[J", end = "")
    print("\033[1A", end="\r")

    if commandsUsed == 0:
        print(f"/   Plays: {timesPlayed}x   < SLOT MACHINE >   Money: {moneyTotal}$  \ \n")
    else:
        print(f"/   Plays: {timesPlayed}x   < SLOT MACHINE >   Money: {moneyTotal}$  \ (Commands: {commandsUsed}x )\n")
    print(f"\ 😈 -50% | 🍒 {scoreList[1]}$ | 🍊 {scoreList[2]}$ | 🍌 {scoreList[3]}$ | 🍈 {scoreList[4]}$ / \n")

def clear_lines(amount):
    for i in range(0, amount):
        print("\033[1A", end="\r")

#Start
clear_slots()
print("--==============--")
print("[ w e l c o m e ] ")
print("--==============--")

#Keep gameplay going as long as playing is true
while(playing):
    #Ask the player if they want to play
    if (timesPlayed == 0):
        moneyTotal = startingMoney
        answer = str(input("\n\nSpin the slots? (-100$)\n> "))
    elif not moneyTotal - spinCost < 0:
        answer = str(input("\n\nPlay again? (-100$)\n> "))
    else:
        playing = False
        print("\n\nYou can't afford to keep spinning!")
        time.sleep(2)
        print(f"* You are forced to quit after playing {timesPlayed} times...\n\n")
        time.sleep(0.5)
        print(f"Starting amount: {startingMoney}$")
        time.sleep(0.5)
        print(f"Money earned: {moneyEarnedTotal}$")
        time.sleep(0.5)
        if jackpotsHit != 0:
            print(f"Jackpots hit: {jackpotsHit}x")
            time.sleep(0.5)
        print(f"Money lost: {moneyLostTotal}$")
        time.sleep(1)
        print(f"\nTotal: {moneyTotal}$\n\n")
        time.sleep(2)
        str(input("\n\nPress enter to close: "))
        break

    #Check if the answer isnt no
    if (answer.lower() in noAnswers):
        playing = False
        clear_all()
        if timesPlayed != 0:
            print(f"* You quit after playing {timesPlayed} times...\n\n")
            time.sleep(2)
            print(f"Starting amount: {startingMoney}$")
            time.sleep(0.5)
            print(f"Money earned: {moneyEarnedTotal}$")
            time.sleep(0.5)
            if jackpotsHit != 0:
                print(f"Jackpots hit: {jackpotsHit}x")
                time.sleep(0.5)
            print(f"Money lost: {moneyLostTotal}$")
            time.sleep(1)
            print(f"\nTotal: {moneyTotal}$\n\n")
            time.sleep(2)
            str(input("\n\nPress enter to close: "))
            break
        else:
            print("* You refuse to gamble...\n")
            time.sleep(2)
            print("Now you get to keep your 1000$ :)\n\n\n")
            time.sleep(2)
            str(input("\n\nPress enter to close: "))
            break    
    else:
        timesPlayed += 1
        moneyTotal -= spinCost
        moneyLostTotal += spinCost

        slot1 = random.randint(0, 4)
        slot2 = random.randint(0, 4)
        slot3 = random.randint(0, 4)

        if answer.lower() == "bigwin":
            commandsUsed += 1
            slot1 = 4
            slot2 = 4
            slot3 = 4
        elif answer.lower() == "forcejackpot":
            commandsUsed += 1
            slot1 = random.randint(1, 4)
            slot2 = slot1
            slot3 = slot1
        elif answer.lower() == "forcewin":
            commandsUsed += 1
            slot1 = random.randint(1, 4)
            slot2 = slot1
        elif answer.lower() == "bigloss":
            commandsUsed += 1
            slot1 = 0
            slot2 = 0
            slot3 = 0
        elif answer.lower() == "forceloss":
            commandsUsed += 1
            slot1 = 0
            slot2 = 0
            slot3 = random.randint(1, 4)

        slotValues = [slot1, slot2, slot3]

        #display spin
        clear_slots()
        print("--== Spinning ==--")
        print("[ __ ][ __ ][ __ ]")
        print("--==============--")
        print(f"- {spinCost}$")
        time.sleep(1)

        clear_slots()
        print("--== Spinning ==--")
        print(f"[ {emojiList[slot1]} ][ __ ][ __ ]")
        print("--==============--")
        time.sleep(1)

        clear_slots()
        print("--== Spinning ==--")
        print(f"[ {emojiList[slot1]} ][ {emojiList[slot2]} ][ __ ]")
        print("--==============--")
        time.sleep(1.5)
        
        #calculate earnings
        moneyEarned = 0

        if slot1 == slot2 == slot3:
            if slot1 != 0:
                jackpotsHit += 1

                moneyEarned = scoreList[slot1] * jackpotMultiplier
                moneyEarnedTotal += scoreList[slot1] *jackpotMultiplier
                moneyTotal += scoreList[slot1] * jackpotMultiplier

            else:
                moneyEarned = -moneyTotal
                moneyLostTotal += moneyTotal
                moneyTotal = 0
        if slotValues.count(0) == 2:
                moneyEarned = -moneyTotal / 2
                moneyLostTotal += moneyTotal / 2
                moneyTotal /= 2

                moneyEarned = int(moneyEarned)
                moneyLostTotal = int(moneyLostTotal)
                moneyTotal = int(moneyTotal)
        else:
            for i in range(1, 5):
                if slotValues.count(i) == 2:
                    moneyEarned = scoreList[i]
                    moneyEarnedTotal += scoreList[i]
                    moneyTotal += scoreList[i]

        clear_slots()
        #Top display
        if moneyEarned < 0 and slot1 == slot2 == slot3:
            print("--== TOO BAD! ==--")
        elif moneyEarned < 0:
            print("--== Unlucky! ==--")
        elif moneyEarned > 0 and not slot1 == slot2 == slot3:
            print("--== Amazing! ==--")
        elif moneyEarned > 0 and slot1 == slot2 == slot3:
            print("--== JACKPOT! ==--")
        else:
            print("--== Nothing! ==--")

        print(f"[ {emojiList[slot1]} ][ {emojiList[slot2]} ][ {emojiList[slot3]} ]")
        print("--==============--")
        time.sleep(0.5)
        if moneyEarned >= 0:
            print(f"+ {moneyEarned}$")
        else:
            print(f"- {-moneyEarned}$")
        time.sleep(1)