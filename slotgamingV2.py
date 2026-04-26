import random
import math
import time

reward_list = [0, 15, 50, 200, 1000, 0]
symbol_list = ["😈", "🍒", "🍊", "🍌", "🍈", "🌟"]

#options values
cash_highscore = 0

starting_cash = 1000
spin_cost = 100
jackpot_multiplier = 10
spin_speed_multiplier = 1

#game values
cash_amount = starting_cash
cash_earned = 0
cash_lost = 0

times_played = 0
jackpots_hit = 0
cheats_used = 0

spin_earnings = 0

#Answers  and lists
answer = ""
no_answers_list = ["no", "n", "nope", "nah", "nuh", "not", "leave", "exit", "out", "refuse", "close", "end", "stop", "pass", "back", "quit"]

menu_commands_list = ["spin      -    (Press enter or type spin to play)", "info      -    (Learn how the game works)", "cheats    -    (Show a list of cheat commands)"]
cheatslist_commands_list = ["bigwin          -    (Garantees 3 melons)", "gimmejackpot    -    (Gives a random jackpot)", "gimmewin        -    (Gives at least 2 of the same)", "gimmeloss       -    (Garantees 2 devils)", "bigloss         -    (Garantees 3 devils)", "doubleyippee    -    (Gives at least 2 stars)", "tripleyippee    -    (Garantees 3 stars)"]

menu_input_list = ["back", "menu", "title", "title screen", "titlescreen", "main", "main menu", "mainmenu", "home", "return", "house"]
spin_input_list = ["", " ", "spin", "play", "go", "start", "enter", "begin"]
cheat_input_list = ["bigwin", "gimmejackpot", "gimmewin", "gimmeloss", "bigloss", "doubleyippee", "tripleyippee"]
infomenu_input_list = ["info", "information", "help", "how to play", "how", "help me"]
cheatsmenu_input_list = ["cheats", "cheat", "hack", "hacks", "command", "commands"]


def clear_data():
    global answer, cash_highscore, starting_cash, spin_cost, jackpot_multiplier, spin_speed_multiplier, cash_amount, cash_earned, cash_lost, times_played, jackpots_hit, cheats_used, spin_earnings
    cash_amount = starting_cash
    cash_earned = 0
    cash_lost = 0

    times_played = 0
    jackpots_hit = 0
    cheats_used = 0

    spin_earnings = 0

def clear_all():
    print("\033[H\033[J", end="")
    print("\033[1A", end="\r")

def clear_lines(amount):
    for i in range(0, amount):
        print("\033[1A", end="\r")

def intro_logo():
    clear_all()
    print("***********************************************************")
    time.sleep(0.1)
    print("***********************************************************")
    time.sleep(0.1)
    print("|                                                         |")
    time.sleep(0.1)
    print("|                                                         |")
    time.sleep(0.1)
    print("|                > noomstuff productions <                |")
    time.sleep(0.1)
    print("|                                                         |")
    time.sleep(0.1)
    print("|                                                         |")
    time.sleep(0.1)
    print("***********************************************************")
    time.sleep(0.1)
    print("***********************************************************\n")
    time.sleep(1)

    for i in range(0, 3):
        clear_all()
        print("***********************************************************")
        print("***********************************************************")
        print("|                                                         |")
        print("|                       Welcome to:                       |")
        print("|                                                         |")
        print("|                          -----                          |")
        print("|                                                         |")
        print("***********************************************************")
        print("***********************************************************\n")
        time.sleep(0.4)

        clear_all()
        print("***********************************************************")
        print("***********************************************************")
        print("|                                                         |")
        print("|                       Welcome to:                       |")
        print("|              - = [ B I G   G A M B A ] = -              |")
        print("|                          -----                          |")
        print("|                                                         |")
        print("***********************************************************")
        print("***********************************************************\n")
        time.sleep(0.5)

    time.sleep(0.5)
    clear_all()

def print_header():
    clear_all()
    print("***********************************************************")
    print("|              - = [ B I G   G A M B A ] = -              |")
    print("|                          -----                          |")
    print("***********************************************************\n")
    time.sleep(0.5)

def clear_slots():
    print("\033[H\033[J", end = "")
    print("\033[1A", end="\r")

    if cash_highscore <= 1000 and cheats_used == 0:
        print(f"/                  < B I G  G A M B A >                 \ ")
    elif cash_highscore > 1000 and cheats_used == 0:
        print(f"/  (Highest: {cash_highscore}$) < B I G  G A M B A >                 \ ")
    elif cash_highscore <= 1000 and cheats_used != 0:
        print(f"/                  < B I G  G A M B A >  (Cheated: {cheats_used}x)  \ ")
    elif cash_highscore > 1000 and cheats_used != 0:
        print(f"/  (Highest: {cash_highscore}$) < B I G  G A M B A >   (Cheated: {cheats_used}x)  \ ")
    
    print("#                                                        #")
    print(f"# {symbol_list[0]} -50% | {symbol_list[1]} {reward_list[1]}$ | {symbol_list[2]} {reward_list[2]}$ | {symbol_list[3]} {reward_list[3]}$ | {symbol_list[4]} {reward_list[4]}$ | {symbol_list[5]} x2 #")
    print("#                                                        #")
    print(f"\   (Plays: {times_played}x)       (Jackpot: {jackpot_multiplier}x)     (Cash: {cash_amount}$)  / \n\n")

def main_menu():
    print_header()
    print("Command List")
    for i in range(0, len(menu_commands_list)):
        time.sleep(0.1)
        print(f"    • {menu_commands_list[i]}")
    prompt_user()

def cheatslist():
    print_header()
    print("Cheats can be used to force certain outcomes")
    print("Using cheats will disable getting highscores that round\n")
    
    print("Command List")
    for i in range(0, len(cheatslist_commands_list)):
        time.sleep(0.1)
        print(f"    • {cheatslist_commands_list[i]}")
    time.sleep(0.1)
    print("\n• Back    -    (Return to menu)")
    prompt_user()

def info():
    print_header()
    print("How to play")
    time.sleep(0.1)
    print(f"    • You start with out 1000$, each spin costs 100$")
    time.sleep(0.1)
    print(f"    • Press enter to spin the slots")
    time.sleep(0.1)
    print(f"    • Get at least 2 of the same symbol to gain its reward")
    time.sleep(0.1)
    print(f"    • Getting 3 of the same symbol is a jackpot giving x{jackpot_multiplier} of the reward")
    time.sleep(0.1)
    print(f"    • After each spin you can stop playing and cash out by typing 'no', 'stop' or 'quit'")
    time.sleep(0.1)
    
    print("\nSymbols")
    time.sleep(0.1)
    print(f"    {symbol_list[0]}    =    Lose 50% of cash (Jackpot = Lose all cash)")
    time.sleep(0.1)
    print(f"    {symbol_list[1]}    =    Get {reward_list[1]}$")
    time.sleep(0.1)
    print(f"    {symbol_list[2]}    =    Get {reward_list[2]}$")
    time.sleep(0.1)
    print(f"    {symbol_list[3]}    =    Get {reward_list[3]}$")
    time.sleep(0.1)
    print(f"    {symbol_list[4]}    =    Get {reward_list[4]}$")
    time.sleep(0.1)
    print(f"    {symbol_list[5]}    =    Double your cash (Jackpot = Triple your cash)")
    time.sleep(0.1)
    
    print("\n• Back    -    (Return to menu)")
    prompt_user()

def prompt_user():
    global answer
    answer = str(input("\nEnter a command: \n> "))
    if (answer.lower() in menu_input_list): #menu
        main_menu()
    elif (answer.lower() in spin_input_list or answer.lower() in cheat_input_list): #spin
        spin_intro()
    elif (answer.lower() in infomenu_input_list): #infomenu
        info()
    elif (answer.lower() in cheatsmenu_input_list): #cheatsmenu
        cheatslist()
    else:
        invalid_answer()

def invalid_answer():
    clear_lines(3)
    answer = str(input("\nInvalid command! Try again: \n> "))
    if (answer.lower() in menu_input_list):
        main_menu()
    elif (answer.lower() in spin_input_list):
        spin_intro()
    elif (answer.lower() in cheatsmenu_input_list):
        cheatslist()
    else:
        invalid_answer()

def options_menu():
    clear_all()

def commands_menu():
    clear_all()

def commands_menu():
    clear_all()

def spin_intro():
    clear_data()
    clear_all()

    print("/                  < B I G  G A M B A >                  \ ")
    time.sleep(0.1)
    print("#                                                        #")
    time.sleep(0.1)
    print("#                                                        #")
    time.sleep(0.1)
    print("#                                                        #")
    time.sleep(0.1)
    print("\                                                        / \n\n")

    time.sleep(1)
    clear_slots()
    time.sleep(1)
    spin()
    

def spin():
    global answer, cash_highscore, starting_cash, spin_cost, jackpot_multiplier, spin_speed_multiplier, cash_amount, cash_earned, cash_lost, times_played, jackpots_hit, cheats_used, spin_earnings

    times_played += 1
    cash_amount -= spin_cost
    cash_lost += spin_cost

    slot1_value = random.randint(0, len(reward_list) -1)
    slot2_value = random.randint(0, len(reward_list) -1)
    slot3_value = random.randint(0, len(reward_list) -1)

    if answer.lower() == "bigwin":
        cheats_used += 1
        slot1_value = slot2_value = slot3_value = 4
    elif answer.lower() == "gimmejackpot":
        cheats_used += 1
        slot1_value = slot2_value = slot3_value = random.randint(1, len(reward_list) - 1)
    elif answer.lower() == "gimmewin":
        cheats_used += 1
        slot1_value = slot2_value = random.randint(1, len(reward_list) - 1)
    elif answer.lower() == "gimmeloss":
        cheats_used += 1
        slot1_value = slot2_value = 0
        slot3_value = random.randint(1, len(reward_list) - 1)
    elif answer.lower() == "bigloss":
        cheats_used += 1
        slot1_value = slot2_value = slot3_value = 0
    elif answer.lower() == "doubleyippee":
        cheats_used += 1
        slot1_value = slot2_value = 5
        slot3_value = random.randint(1, len(reward_list) - 1)
    elif answer.lower() == "tripleyippee":
        cheats_used += 1
        slot1_value = slot2_value = slot3_value = 5

    slot_values = [slot1_value, slot2_value, slot3_value]

    # Display spin process
    clear_slots()
    print("                | --== <Spinning> ==-- |")
    print("                | [ __ ] [ __ ] [ __ ] |")
    print("                | --================-- |\n")
    print(f"                        - {spin_cost}$")
    time.sleep(1 / spin_speed_multiplier)

    clear_slots()
    print("                | --== <Spinning> ==-- |")
    print(f"                | [ {symbol_list[slot1_value]} ] [ __ ] [ __ ] |")
    print("                | --================-- |\n")
    time.sleep(1 / spin_speed_multiplier)

    clear_slots()
    print("                | --== <Spinning> ==-- |")
    print(f"                | [ {symbol_list[slot1_value]} ] [ {symbol_list[slot2_value]} ] [ __ ] |")
    print("                | --================-- |\n")
    time.sleep(1.5 / spin_speed_multiplier)
        
    # Calculate earnings
    spin_earnings = 0

    if slot1_value == slot2_value == slot3_value:
        if slot1_value == 5:  # x3 Multiply
            jackpots_hit += 1
            spin_earnings = cash_amount * 2
            cash_earned += spin_earnings * 2
            cash_amount *= 3
        elif slot1_value == 0:  # Lose everything
            spin_earnings = -cash_amount
            cash_lost += -spin_earnings
            cash_amount = 0
        else:  # Regular Jackpot
            jackpots_hit += 1
            spin_earnings = reward_list[slot1_value] * jackpot_multiplier
            cash_earned += spin_earnings
            cash_amount += spin_earnings
    else:
        if slot_values.count(0) == 2:  # -50% Loss
            spin_earnings = -cash_amount / 2
            cash_lost += -spin_earnings
            cash_amount /= 2

            spin_earnings = int(spin_earnings)
            cash_lost = int(cash_lost)
            cash_amount = int(cash_amount)
        elif slot_values.count(5) == 2:  # x2 Multiply
            spin_earnings = cash_amount
            cash_earned += spin_earnings
            cash_amount += spin_earnings
        else:
            for i in range(1, len(reward_list) -1):
                if slot_values.count(i) == 2:  # Regular Win
                    spin_earnings = reward_list[i]
                    cash_earned += spin_earnings
                    cash_amount += spin_earnings

    clear_slots()
        
    #Top display
    if spin_earnings < 0:
        msg = "TOO BAD!" if slot1_value == slot2_value == slot3_value else "Unlucky!"
    elif slot1_value == slot2_value == slot3_value == 5:
        msg = "TRIPLED!"   
    elif spin_earnings > 0:
        msg = "JACKPOT!" if slot1_value == slot2_value == slot3_value else "Amazing!"     
    else:
        msg = "Nothing!"
        
    print(f"                | --== <{msg}> ==-- |")
    print(f"                | [ {symbol_list[slot1_value]} ] [ {symbol_list[slot2_value]} ] [ {symbol_list[slot3_value]} ] |")
    print(f"                | --================-- |\n")
    time.sleep(0.5)
    if spin_earnings >= 0:
        print(f"                        + {spin_earnings}$")
    else:
        print(f"                        - {-spin_earnings}$")
    time.sleep(1 * spin_speed_multiplier)
        
    if cash_amount >= spin_cost:
        answer = input("\n\n    Play again? (-100$)\n    > ")
        if answer.lower() not in no_answers_list:
            spin()
        else:
            spin_results()
        
    else:
        print("\n\n    You can't afford to keep spinning!")
        time.sleep(2)
        spin_results()
            

def spin_results():
    global answer, cash_highscore, starting_cash, spin_cost, jackpot_multiplier, spin_speed_multiplier, cash_amount, cash_earned, cash_lost, times_played, jackpots_hit, cheats_used, spin_earnings

    if not cash_amount - spin_cost < 0:
        clear_all()
        print(f"• You quit after playing {times_played} times...\n\n")
        time.sleep(2)
    else:
        print(f"\n\n\n• You are forced to quit after playing {times_played} times...\n\n")
        time.sleep(0.5)

    print(f"    Starting amount:    {starting_cash}$")
    time.sleep(0.5)
    print(f"    Cash earned:       +{cash_earned}$")
    time.sleep(0.5)
    if jackpots_hit != 0:
        print(f"    Jackpots hit:       {jackpots_hit}x")
        time.sleep(0.5)
    print(f"    Cash lost:         -{cash_lost}$")
    time.sleep(1)
    print(f"\n    Total:              {cash_amount}$")
    time.sleep(1)
    if cheats_used != 0:
        print(f"    Cheats used:        {cheats_used}x")
    elif cash_amount > cash_highscore and cash_amount > starting_cash:
        print("    * New highscore! *")
        cash_highscore = cash_amount
        time.sleep(0.5)
    time.sleep(2)

    str(input("\n\nPress enter to continue: "))
    main_menu()

intro_logo()
main_menu()