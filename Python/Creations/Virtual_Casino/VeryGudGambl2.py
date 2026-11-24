import sys
import time
import pygame
import random
import os
import json

žetony = 1000
data = {
    "žetony": 1000
}
# SAVE def
def save_game():
    global data
    with open("save.json", "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)
    time.sleep(1); sys.exit(print("Game saved!"))

# LOAD def
def load_game():
    global data
    if os.path.exists("save.json"):
        with open("save.json", "r", encoding="utf-8") as file:
            data = json.load(file)
        print("Game loaded!")
        time.sleep(0.25)
    else:
        print("No such file exists!")
        time.sleep(1)

def žetony_check():
    global žetony
    if žetony <= 0:
        print(f"You lost. You have less than 0 chips left. {žetony} chips left")
        time.sleep(4)
        sys.exit()
    else:
        žetony == data["žetony"]
def clear_screen():
    os.system("cls")
def slots():
    global žetony
    while True:
        clear_screen()
        print("You can bet 10, 20, 50, 100, 200 or 500 chips. You get chips by the multiply of your bet and the three same numbers")
        vsazení = int(input("> "))
        if vsazení == 10 or vsazení == 20 or vsazení ==50 or vsazení == 100 or vsazení ==200 or vsazení ==500:
            if vsazení > žetony:
                print(f"Invalid bet. You have {žetony} chips left")
                time.sleep(4)
                continue
            else:
                slot1 = random.randint(1, 7)
                slot2 = random.randint(1, 7)
                slot3 = random.randint(1, 7)
                if slot1 == 1 and slot2 == 1 and slot3 == 1:
                    vyhra = vsazení * 1
                    žetony += vyhra
                    print (f"""You won {vyhra} chips. Now you have {žetony}
|{slot1}|{slot2}|{slot3}|""")
                    time.sleep(5)
                elif slot1 == 2 and slot2 == 2 and slot3 == 2:
                    vyhra = vsazení * 2
                    žetony += vyhra
                    print (f"""You won {vyhra} chips. Now you have {žetony}
|{slot1}|{slot2}|{slot3}|""")
                    time.sleep(5)
                elif slot1 == 3 and slot2 == 3 and slot3 == 3:
                    vyhra = vsazení * 3
                    žetony += vyhra
                    print (f"""You won {vyhra} chips. Now you have {žetony}
|{slot1}|{slot2}|{slot3}|""")
                    time.sleep(5)
                elif slot1 == 4 and slot2 == 4 and slot3 == 4:
                    vyhra = vsazení * 4
                    žetony += vyhra
                    print (f"""You won {vyhra} chips. Now you have {žetony}
|{slot1}|{slot2}|{slot3}|""")
                    time.sleep(5)
                elif slot1 == 5 and slot2 == 5 and slot3 == 5:
                    vyhra = vsazení * 5
                    žetony += vyhra
                    print (f"""You won {vyhra} chips. Now you have {žetony}
|{slot1}|{slot2}|{slot3}|""")
                    time.sleep(5)
                elif slot1 == 6 and slot2 == 6 and slot3 == 6:
                    vyhra = vsazení * 6
                    žetony += vyhra
                    print (f"""You won {vyhra} chips. Now you have {žetony}
|{slot1}|{slot2}|{slot3}|""")
                    time.sleep(5)
                elif slot1 == 7 and slot2 == 7 and slot3 == 7:
                    vyhra = vsazení * 7
                    žetony += vyhra
                    print (f"""You won {vyhra} chips. Now you have {žetony}
|{slot1}|{slot2}|{slot3}|""")
                    time.sleep(5)
                else:
                    žetony -= vsazení
                    žetony_check()
                    print(f"""You lost {vsazení} chips now you have {žetony} chips left
|{slot1}|{slot2}|{slot3}|""")
                    time.sleep(5)
        else:
            print("Invalid bet")
            time.sleep(2)
            continue
        while True:
            clear_screen()
            print("""Play again?
[1] Yes
[2] No""")
            cn1 = input("> ")
            if cn1 == "1":
                break
            elif cn1 == "2":
                return
            else:
                print("Invalid input")
                continue
def blackjack():
    global žetony
    while True:
        balicek = [
    1, 2, 3, 4, 5, 6, 7, 8, 9, 10,
    10, 10, 10,
    1, 2, 3, 4, 5, 6, 7, 8, 9, 10,
    10, 10, 10,
    1, 2, 3, 4, 5, 6, 7, 8, 9, 10,
    10, 10, 10,
    1, 2, 3, 4, 5, 6, 7, 8, 9, 10,
    10, 10, 10
]

        print("How much do you want to bet?")
        vsazení1 = int(input("> "))
        if vsazení1 > žetony:
            print(f"You dont have enough chips. Chips remaining {žetony}")
            continue
        else:
            hrbl1 = random.choice(balicek)
            hrbl2 = random.choice(balicek)
            hrblb1 = random.choice(balicek)
            hrblb2 = random.choice(balicek)
            ruka = hrbl1 + hrbl2
            bank = hrblb1 + hrblb2
            while True:
                if ruka == 21:
                    žetony += vsazení1 * 4
                    print("BLACKJACK")
                    break
                elif bank == 21:
                    print(f"Bank has a BlackJack you lost {vsazení1}")
                    print(f"""You have {hrbl1} + {hrbl2}
[1] Hit
[2] Stand""")
                blc = input("> ")
                if blc =="1":
                    hrbl3 = random.randint
                elif blc == "2":
                    hrblb3 = random.randint(balicek)
                    bank + hrblb3
                    if bank > 21:
                        print("You won")
                    else:
                        if bank > 15:
                            if ruka > bank:
                                žetony += vsazení1 * 2
                                print("You won")
                            elif ruka < bank:
                                print(f"You lost {vsazení1}")
                        else:
                            hrblb4 = random.randint(balicek)
                else:
                    print("Invalid input")
                    continue
def roulete():
    global žetony
    while True:
        žetony_check()
        clear_screen()
        RED = [1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29, 31, 33, 35]
        BLACK = [2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 34, 36]
        GREEN = [0]
        LOW = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18]
        HIGH = [19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36,]
        while True:
            print("How much do you want to bet? 10, 20, 50, 100, 200 or 500 chips.")
            vsazení2 = int(input("> "))
            if vsazení2 == 10 or vsazení2 == 20 or vsazení2 ==50 or vsazení2 == 100 or vsazení2 ==200 or vsazení2 ==500:
                if vsazení2 > žetony:
                    print("Cannot bet more chips than you have")
                    continue
                else:
                    print("""On what?
[1] Red
[2] Black
[3] Green
[4] Low
[5] High
[6] Number""")
                    modee = input()
                    if modee == "1":
                        red = random.randint(0, 36)
                        if red in RED:
                            vyhra2 = vsazení2 * 2
                            žetony += vyhra2
                            print(f"""You won {vyhra2} chips. You have {žetony} chips.
|{red}| |Red|""")
                            time.sleep(4)
                        else:
                            žetony -= vsazení2
                            žetony_check()
                            print(f"""You lost {vsazení2} chips. You have {žetony} Chips left
|{red}| |Black|""")
                            time.sleep(4)
                    elif modee == "2":
                        black = random.randint(0, 36)
                        if black in BLACK:
                            vyhra2 = vsazení2 * 2
                            žetony += vyhra2
                            print(f"""You won {vyhra2} chips. You have {žetony} chips.
|{black}| |Black|""")
                            time.sleep(4)
                        else:
                            žetony -= vsazení2
                            žetony_check()
                            print(f"""You lost {vsazení2} chips. You have {žetony} Chips left
|{black}| |Red|""")
                            time.sleep(4)
                    elif modee == "3":
                        green = random.randint(0, 36)
                        if green in GREEN:
                            vyhra2 = vsazení2 * 3
                            žetony += vyhra2
                            print(f"""You won {vyhra2} chips. You have {žetony} chips.
|{green}|""")
                            time.sleep(4)
                        else:
                            žetony -= vsazení2
                            žetony_check()
                            print(f"""You lost {vsazení2} chips. You have {žetony} Chips left
|{green}|""")
                            time.sleep(4)
                    elif modee == "4":
                        low = random.randint(0, 36)
                        if low in LOW:
                            vyhra2 = vsazení2 * 2
                            žetony += vyhra2
                            print(f"""You won {vyhra2} chips. You have {žetony} chips.
|{low}|""")
                            time.sleep(4)
                        else:
                            žetony -= vsazení2
                            žetony_check()
                            print(f"""You lost {vsazení2} chips. You have {žetony} Chips left
|{low}|""")
                            time.sleep(4)
                    elif modee == "5":
                        high = random.randint(0, 36)
                        if high in HIGH:
                            vyhra2 = vsazení2 * 2
                            žetony += vyhra2
                            print(f"""You won {vyhra2} chips. You have {žetony} chips.
|{high}|""")
                            time.sleep(4)
                        else:
                            žetony -= vsazení2
                            žetony_check()
                            print(f"""You lost {vsazení2} chips. You have {žetony} Chips left
|{high}|""")
                            time.sleep(4)
                    elif modee == "6":
                        print("""Pick number from 0 to 36""")
                        cislo = input("> ")
                        number = random.randint(0, 36)
                        if cislo == number:
                            vyhra2 = vsazení2 * 36
                            žetony += vyhra2
                            print(f"""You won {vyhra2} chips. You have {žetony} chips.
|{number}|""")
                            time.sleep(4)
                        else:
                            žetony -= vsazení2
                            žetony_check()
                            print(f"""You lost {vsazení2} chips. You have {žetony} Chips left
|{number}|""")
                            time.sleep(4)
            else:
                print("Invalid input")
                time.sleep(3)
                continue
            while True:
                print("""Do you want to play again?
[1] Yes
[2] No""")
                again = input("> ")
                if again == "1":
                    break
                elif again == "2":
                    return

def shutdown():
    print("Nope")
while True:
    žetony_check()
    clear_screen()

    print(f"""Welcome to the casino you can choose multiple machines such as
[1] Slots
[2] Blackjack
[3] Roulete
[4] Save and Exit
[5] Load 
{žetony} Chips left
More coming soon""")
    gamemode = input("> ")
    if gamemode == "1":
        slots()
    elif gamemode == "2":
        blackjack()
    elif gamemode == "3":
        roulete()
    elif gamemode == "4":
        save_game
    elif gamemode == "5":
        load_game
    else:
        print("Invalid input")
        continue
