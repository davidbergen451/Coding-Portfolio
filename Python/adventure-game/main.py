import os
import random
import sys
import time


class RestartChoice(Exception):
    pass


class RestartStory(Exception):
    pass


class QuitGame(Exception):
    pass


fastspeed = 0.25
section_checkpoint = None

cookie_cost = 15
coke_cost = 30
medkit_cost = 50
super_heal_cost = 70
bag_of_chips_cost = 60
free_escape_ticket_cost = 20


def game_sleep(seconds):
    """Sleep for the requested delay; Ctrl+C can still stop the game."""
    time.sleep(max(0, seconds))


def sleep_animation(message="You regained your strength while sleeping; your health is now:"):
    """Play the sleeping animation and restore player health."""
    global health
    for _ in range(9):
        print("z")
        game_sleep(0.05)
        print(" z")
        game_sleep(0.025)
        print("  z")
        game_sleep(0.05)
        health += random.randint(1, 3)
        print(message, health)
        print("z")
        game_sleep(0.025)
        print(" z")
        game_sleep(0.05)
        print("  z")
        game_sleep(0.025)


def iamspeed():
    """Let the player choose the text speed."""
    global fastspeed
    while True:
        choice = input("Text speed: [1] Fast  [2] Normal  [3] Slow : ").strip()
        if choice in {"", "1"}:
            fastspeed = 0.05
            return
        if choice == "2":
            fastspeed = 0.25
            return
        if choice == "3":
            fastspeed = 0.5
            return
        print("Please choose 1, 2, or 3.")


def save_section_checkpoint():
    """Save the mutable state at the start of a story section."""
    global section_checkpoint
    state_names = [
        "randomhp", "health", "cash", "vardebbugger", "police", "safe",
        "wep", "run", "apple", "free_escape_ticket", "bag_of_chips",
        "super_heal", "medkit", "coke", "cookie", "turtle", "impostercall",
        "evasiveness", "newfriends", "sewers", "secretending", "explosives",
        "baseballbat", "weaponthingy", "code"
    ]
    section_checkpoint = {name: globals().get(name) for name in state_names}


def restore_game_state(state):
    """Restore a previously saved section state."""
    if state:
        globals().update(state)


def game_input(prompt):
    """Read input and provide restart/quit commands at any choice."""
    answer = input(prompt).strip()
    command = answer.lower()
    if command in {"r", "restart"}:
        raise RestartChoice()
    if command in {"q", "quit"}:
        raise QuitGame()
    return answer


def reset_game_state():
    """Reset all mutable game state so a new run starts cleanly."""
    global randomhp, health, cash, vardebbugger, police, safe, wep, run, apple
    global free_escape_ticket, bag_of_chips, super_heal, medkit, coke, cookie
    global turtle, impostercall, evasiveness, newfriends, sewers, secretending
    global explosives, baseballbat, weaponthingy, code

    randomhp = random.randint(60, 85)
    health = randomhp
    cash = 0
    vardebbugger = 0
    police = 0
    safe = 0
    wep = 0
    run = 0
    apple = 0
    free_escape_ticket = 0
    bag_of_chips = 0
    super_heal = 0
    medkit = 0
    coke = 0
    cookie = 0
    turtle = 0
    impostercall = 0
    evasiveness = 0
    newfriends = 0
    sewers = 0
    secretending = 0
    explosives = 0
    baseballbat = 0
    weaponthingy = "bare hands"
    code = 0


def game_over(reason="You died."):
    """Offer a restart of the current section, a full story restart, or quit."""
    print(f"\n{reason}")
    while True:
        choice = input(
            "[1] Restart choice/section  [2] Restart story  [3] Quit\n> "
        ).strip().lower()

        if choice in {"1", "c", "choice", "r", "restart"}:
            raise RestartChoice()
        if choice in {"2", "s", "story"}:
            raise RestartStory()
        if choice in {"3", "q", "quit"}:
            raise QuitGame()
        print("Please choose 1, 2, or 3.")


def settings():
    print("proceeding...\n")
    iamspeed()


def use_de_items():
    """Use one available healing item when health reaches zero."""
    global health, apple, bag_of_chips, super_heal, medkit, coke, cookie, evasiveness
    items = [
        ("super heal", "super_heal", 75), ("medkit", "medkit", 51),
        ("bag of chips", "bag_of_chips", None), ("apple", "apple", 15),
        ("coke", "coke", 15), ("cookie", "cookie", 15)
    ]
    for label, attr, amount in items:
        if globals().get(attr, 0) > 0:
            globals()[attr] -= 1
            print(f"You used a {label} to avoid dying of low health.")
            if attr == "bag_of_chips":
                for _ in range(random.randint(16, 21)):
                    health += random.randint(1, 5)
            else:
                health += amount
            if attr == "coke":
                evasiveness += 1
            print("Your health is now:", health)
            return True
    return False


def healthcheck():
    """Handle critical health once, without recursively consuming all inventory."""
    if health > 0:
        return True
    if use_de_items() and health > 0:
        return True
    game_over("You died of low health.")


def startup():
    """Simple startup screen."""
    print("\nStarting David's Adventure...")
    game_sleep(0.25)
    print("Loading...")
    game_sleep(0.25)
    print("Let's begin.\n")


def part1():
    global cash, health, apple, baseballbat, newfriends, weaponthingy
    print("You have just moved to a new house in a new neighborhood.")
    game_sleep(fastspeed)

    cash += random.randint(9, 21)
    print("You just checked your wallet and found you have:", cash, "cash to start with")
    print("You are tired from the move and have:", health, "health")

    lets_go = game_input("Do you want to explore the house (1) or look around outside? (2) ")
    baseballbat = 0
    newfriends = 0

    if lets_go == "1":
        random_number = random.randint(1, 10)
        if random_number < 3:
            print("You didn't find anything in the house; the previous owners cleaned up well.")
        elif random_number in (4, 9):
            print("You found an apple!")
            apple += 1
        else:
            print("You found a baseball bat (old)")
            baseballbat = 1
            weaponthingy = "baseball bat"
    else:
        go_ahead = game_input("You go outside and see your neighbor's house. It looks old, dusty, and deserted. Check it out? (y/n) ")
        if "y" in go_ahead.lower():
            print("You go inside and find an old, grey-haired man sleeping on the couch.")
            wake = game_input("Wake him up? (y/n) ")
            if "y" in wake.lower():
                print("He is mad and starts yelling at you.")
                game_sleep(1)
                print("You turn around to leave.")
                game_sleep(0.5)
                print("The man says, 'WAIT!'")
                game_sleep(1)
                print("You stop and decide to talk with him for a while.")
                game_sleep(1)
                print("You end up being good friends after a quick chat and discover that you are related.")
                game_sleep(1)
                newfriends = 1
            else:
                print("That was a close call.")
        else:
            print("You just avoided death.")

    starve = game_input("It's lunch time, go to the fridge to look for food? (y/n) ")
    if "n" in starve.lower():
        print("you died of extreme hunger...")
        game_over()
    else:
        print("there is no food...\nhowever...\nyou find a magnet on the fridge with a number on it")
        ded = game_input("call the number? (y/n) ")
        if "y" in ded.lower():
            print("a voice says, 'hello, and welcome to Little Nero's, pizza is free today, how may I help you?'")
            order_poison = game_input("order free pizza? (y/n) ")
            if "y" in order_poison.lower():
                print("you ordered free pizza and it should come soon...")
                game_sleep(5)
                print("you heard an angry grunt and a bang")
                answer_to_robber = game_input("the doorbell rung, answer it? (y/n) ")
                if "y" in answer_to_robber.lower():
                    print("...")
                    game_sleep(1)
                    print("It's the pizza delivery man!")
                    eat_poison = game_input("eat the pizza? (y/n) ")
                    if "y" in eat_poison.lower():
                        health += random.randint(3, 33)
                        print("you ate the pizza and you are satisfied and full.")
                        print("you regained your strength from food, your health is now :", health)
                    else:
                        print("you died of extreme hunger...")
                        game_over()
                else:
                    print("you died of extreme hunger...")
                    game_over()
            else:
                print("you died of extreme hunger...")
                game_over()
        else:
            print("you died of extreme hunger...")
            game_over()


def part2sleep():
    global health, cash, baseballbat, police
    game_sleep(1)
    print("The lights suddenly went out...\nI wonder what happened...\nYou feel very tired from moving.")
    game_sleep(0.5)

    die_in_your_sleep = game_input("Go to sleep? (y/n) ")
    if "y" in die_in_your_sleep.lower():
        print("You went upstairs to sleep.\nGoodnight...")
        game_sleep(0.5)
        sleep_animation()

        print("   *")
        game_sleep(0.1)
        print("BANG!\nCRASH!\nYou heard glass shatter...")
        game_sleep(0.5)
        print("Someone with a crowbar came into your room and attacked you!")

        if baseballbat == 1:
            game_sleep(0.5)
            print("You instinctively defended yourself with the baseball bat.")
            cash += 10
            health -= 5
            healthcheck()
            print("He retreated, dropping 10 bucks on his way out.")
        else:
            die_in_vain = game_input("Call the police? (y/n) ")
            if "y" in die_in_vain.lower():
                game_sleep(0.5)
                print("The person was beating you up until they heard the police, then retreated.")
                health -= random.randint(15, 35)
                healthcheck()
                print("You significantly lost health from the attack; your health is:", health)
                police = 1
            else:
                print("You got beaten to a pulp; he wiped the living daylight out of you...\nMurdered mercilessly...")
                game_over()
    else:
        health -= random.randint(10, 30)
        healthcheck()
        print("You significantly lost health from not sleeping; your health is:", health)
        print("You are very tired; why didn't you go to sleep?")
        game_sleep(0.5)
        print("You look on your phone, and the news says there have been 29 break-ins in your neighborhood recently...")


def part3breakinnight1():
    global health, cash, baseballbat, police
    print("I think it is a good idea to put up some defenses.")
    game_sleep(0.25)
    print("The guy at the store is providing material free because of so many break-ins.")
    game_sleep(0.25)

    die_in_vain2 = game_input("Recommendation: Board up the house? (y/n) ")
    if "y" in die_in_vain2.lower():
        destiny = game_input("Choose a number in the range 1-10: ")

        if destiny in ["1", "3", "7", "9"]:
            print("You did a great job protecting the house.\nYou went upstairs to sleep.\nGoodnight...")
            game_sleep(0.5)
            sleep_animation()
            print("   *")
            if random.randint(1, 3) == 1:
                print("You heard a loud clink, a smash, and an angry grunt...\nYour boards held them back...")
            else:
                print("Two men with crowbars broke into your room and attacked you!")
                game_sleep(0.5)
                if baseballbat == 1:
                    print("You instinctively defended yourself with the baseball bat.")
                    cash += 20
                    health -= 10
                    healthcheck()
                    print("They retreated, dropping 20 bucks on their way out.")
                else:
                    if "y" in game_input("Call the police? (y/n) ").lower():
                        print("They were beating you up until they heard the police, then retreated.")
                        health -= random.randint(15, 40)
                        healthcheck()
                        print("You significantly lost health from the attack; your health is:", health)
                        police = 1
                    else:
                        print("You got beaten to a pulp; they wiped the living daylight out of you...\nMurdered mercilessly...")
                        game_over()

        elif destiny in ["2", "5", "8", "10"]:
            print("You did an okay job protecting the house.")
            if random.randint(1, 5) == 1:
                print("You heard a loud clink, a smash, and an angry grunt...\nYour boards held them back...")
            else:
                print("Two men with crowbars broke into your room and attacked you!")
                game_sleep(0.5)
                if baseballbat == 1:
                    print("You instinctively defended yourself with the baseball bat.")
                    cash += 15
                    health -= 15
                    healthcheck()
                    print("They retreated, dropping 15 bucks on their way out.")
                else:
                    if "y" in game_input("Call the police? (y/n) ").lower():
                        print("They were beating you up until they heard the police, then retreated.")
                        health -= random.randint(20, 50)
                        healthcheck()
                        print("You significantly lost health from the attack; your health is:", health)
                        police = 1
                    else:
                        print("You got beaten to a pulp; they wiped the living daylight out of you...\nMurdered mercilessly...")
                        game_over()

        elif destiny in ["4", "6"]:
            print("You did a perfect job protecting the house.\nYou went upstairs to sleep.\nGoodnight...")
            game_sleep(0.5)
            sleep_animation()
            print("   *")
            if random.randint(1, 2) == 1:
                print("You heard a loud clink, a smash, and an angry grunt...\nYour boards held them back...")
            else:
                print("A man with a crowbar broke into your room and attacked you!")
                game_sleep(0.5)
                if baseballbat == 1:
                    print("You instinctively defended yourself with the baseball bat.")
                    cash += 25
                    health -= 5
                    healthcheck()
                    print("He retreated, dropping 25 bucks on his way out.")
                else:
                    if "y" in game_input("Call the police? (y/n) ").lower():
                        print("He was beating you up until they heard the police, then retreated.")
                        health -= random.randint(10, 20)
                        healthcheck()
                        print("You significantly lost health from the attack; your health is:", health)
                        police = 1
                    else:
                        print("You got beaten to a pulp; he wiped the living daylight out of you...\nMurdered mercilessly...")
                        game_over()
    else:
        print("Okayyyy....")
        game_sleep(1)
        print("Wow, it got late fast.\nI guess we can just go to sleep then...")
        game_sleep(2.5)
        print("BbBaAAaaaAaAANnnNnGGggGgggG!")
        game_sleep(1)
        print("Someone shot you because your house was not boarded up...\nYou died.")
        game_over()


def part4basementventure():
    global health, cash, wep, weaponthingy, code, safe, police

    print("There are bad guys all over the place nowadays...")
    print("The boards can't hold all of them back, we need to do something about it.")
    print("Option: Hide in the basement.")
    print("Option: Look around the house more for any other bad guys.")
    print("Option: Hide in the basement, lock the door, and look around.")

    choice = game_input("What do you choose? ([1],[2],[3]): ")
    police = 0

    if "1" in choice:
        print("You hid in the basement, but you didn't lock the door...")
        game_sleep(2)
        print("They found you and you were stabbed to death.")
        game_over()
    elif "2" in choice:
        print("You found a bad guy!\nBefore you could do anything, he shot you, not so lucky this time...")
        game_over()
    else:
        print("You hid in the basement, locked the door so they can't get in, and found food, weapons, and a little change to spare.")
        print("You ate the food because you were hungry.")
        health += random.randint(15, 25)
        print("Your health is:", health)
        print("Your cash is:", cash)

        if baseballbat == 1:
            print("You don't need a weapon because you already have one.")
            wep = 5
            weaponthingy = "baseball bat"
        else:
            weaponthingy = random.choice(["pitchfork", "crowbar", "hammer", "wrench"])
            print("You found a", weaponthingy)
            wep = 5

    if random.randint(1, 5) < 4:
        print("You found a hidden code!")
        code = random.randint(1234, 7654)
        print(f"{code}!")
        print("They broke through the locked door even though it was locked...\nYou are fighting.")
        health -= 5
        healthcheck()
        game_sleep(1)
        print("You are still fighting.")
        health -= 10
        healthcheck()
        game_sleep(1)
        print("A crook dropped a padlock.")

        if "1" in game_input("Keep fighting [1] or use the extra padlock? ([1]/[2]): "):
            print("You managed to fight 'em all off.")
            print("You lost a lot of health; however, on the bright side, they dropped some spare cash.")
            delta = random.randint(12, 34)
            cash += delta
            health -= delta
            healthcheck()
            print(f"Your health is now: {health} and you have: {cash} cash.")
            safe = 1
        else:
            print("That should hold 'em off for the night, whewf...")
            safe = 1
    else:
        print("They couldn't break through the locked door, whewf...")


def part5store():
    global health, cash, code, safe, turtle, run, newfriends, free_escape_ticket
    global cookie, coke, medkit, super_heal, bag_of_chips

    game_sleep(1)
    print("you are finally safe now\nyou fell asleep in the basement...")
    game_sleep(3)
    sleep_animation("you regained your strength sleep, your health is now :")

    print("I think it is time to head out for some supplies, we are running low")
    if "1" in game_input("get supplies [1] or hide in the basement? "):
        print("okay, lets get some supplies")
        if safe == 1:
            print("you knocked over a painting by accident\nthere is a hidden safe!")
            if "y" in game_input("use the code? (y/n) ").lower():
                print("you used", code, "and it opened!")
                if cash > health:
                    print("there is a medkit!\nyou used the medkit")
                    health += 25
                    print("your health is now :", health)
                else:
                    print("there's some cash!")
                    cash += 25
                    print("your cash is now :", cash)
            else:
                print("you just left it there...")

        if random.randint(1, 2) == 1:
            print("you slipped on ice on the road and hurt yourself")
            health -= 15
            healthcheck()
            print("your health is now :", health)
        else:
            print("you arrived at the store")
    else:
        print("you stayed in the basement")
        turtle = 1

    if turtle == 0:
        drinks = []

        def get_drink_type():
            global cash, cookie, coke, medkit, super_heal, bag_of_chips, free_escape_ticket
            while True:
                print("you have :", cash, "cash")
                extra = "[6] Something for your neighbor $20 \n" if newfriends == 1 else ""
                res = game_input(
                    "What would you like to buy? \n"
                    "[1] Cookie $15 \n[2] Coca Cola $30 \n[3] Medkit $50 \n"
                    f"[4] Super Heal $70 \n[5] Bag Of Chips $60 \n{extra}"
                    "[0] Just leave and get outta here \n> "
                )
                items = {
                    "1": ("cookie", cookie_cost, "Cookie"),
                    "2": ("coke", coke_cost, "Coca Cola"),
                    "3": ("medkit", medkit_cost, "Medkit"),
                    "4": ("super_heal", super_heal_cost, "Super Heal"),
                    "5": ("bag_of_chips", bag_of_chips_cost, "Bag of Chips"),
                }
                if res in items:
                    attr, cost, label = items[res]
                    if cash >= cost:
                        cash -= cost
                        globals()[attr] += 1
                        return label
                    print("I'm sorry, but you need more money to buy that...")
                elif res == "6":
                    if newfriends == 1:
                        if cash >= free_escape_ticket_cost:
                            cash -= free_escape_ticket_cost
                            free_escape_ticket = 1
                            return "Something for your neighbor"
                        print("I'm sorry, but you need more money to buy that...")
                    else:
                        print("*deep sigh*")
                elif res == "0":
                    return "oof"
                else:
                    print("I'm sorry, I did not understand your selection.")

        print("Welcome to the store!")
        order_drink = "y"
        while order_drink == "y":
            drink = get_drink_type()
            if drink == "oof":
                print("oof!\nyou ran out of the store...")
                break
            print(f"Alright, that's a {drink}!")
            drinks.append(drink)
            while True:
                order_drink = game_input("Would you like anything else? (y/n) \n> ").lower()
                if order_drink in ["y", "n"]:
                    break
            if order_drink == "n":
                print("Okay, so I have:")
                for item in drinks:
                    print("-", item)
                name = game_input("Can I get your name please? \n> ")
                print(f"Thanks, {name}! Come again soon!")
            else:
                game_sleep(1)

    if run == 0:
        print("..." if turtle == 1 else "it is late and the shop closed")
    else:
        print("you ran back home")

    if free_escape_ticket == 1:
        print("you gave something to your neighbor\nHe was happy and promised to do something for you in return")


def part6deathpizza():
    global health, cookie, coke, medkit, super_heal, bag_of_chips, apple, evasiveness, impostercall

    print("It's getting late, you feel hungry.")
    if "y" in game_input("Order pizza? (y/n): ").lower():
        print("You phoned the pizza place.\nThe voice is cutting out a little...")
        game_sleep(0.5)
        print("A muffled voice says, '#ello, #nd welc#### to #r# Pizza's, th#re #s a f#ee #i#za give#way , ho# m#y # #elp y#u?'")
        print("Free pizza giveaway?\nYe# th#r# is # fr## piz## give#way.\nI would like a pizza...")
        print("Thank you for your order, the pizza should come soon.")
        impostercall = 1
    else:
        if "y" in game_input("Use your items instead? (y/n): ").lower():
            for _ in range(10):
                for attr, label, boost in [
                    ("apple", "an apple", 15), ("super_heal", "a super heal", 75),
                    ("medkit", "a medkit", 51), ("coke", "a coke", 15), ("cookie", "a cookie", 15)
                ]:
                    if globals()[attr] > 0:
                        globals()[attr] -= 1
                        health += boost
                        if attr == "coke":
                            evasiveness += 1
                        print(f"You used {label}. Your health is now: {health}")
                if bag_of_chips > 0:
                    print("You used a bag of chips.")
                    bag_of_chips -= 1
                    for _ in range(random.randint(16, 21)):
                        health += random.randint(1, 5)
                        print("Your health is now:", health)
        else:
            print("You didn't use your items...")

    if impostercall == 1:
        print("You ordered free pizza and it should come soon...")
        game_sleep(3)
        print("You heard a muffled grunt and a bang.")
        if "y" in game_input("The doorbell rang, answer it? (y/n): ").lower():
            print("...")
            game_sleep(1)
            print("It's the pizza delivery man!")
            game_sleep(2)
            print("Wait a minute... why does he have a weird mask on?\nIT'S AN IMPOSTER!")
            hits = random.randint(9, 27)
        else:
            print("You heard a loud smash.\nThe door broke down.")
            game_sleep(2)
            print("...\nUh oh...\nAN IMPOSTER!")
            hits = random.randint(7, 21)

        for _ in range(hits):
            health -= random.randint(1, 3)
            healthcheck()
            print("You significantly lost health from the imposter, your health is:", health)

        game_sleep(0.5)
        print(f"You managed to beat him back using your {weaponthingy}.")

    game_sleep(3)
    print("It's getting very late.")
    if "y" in game_input("Go to sleep? (y/n): ").lower():
        print("You went upstairs to sleep.\nGoodnight...")
        game_sleep(0.5)
        sleep_animation("You regained your strength during sleep, your health is now:")
    else:
        health -= random.randint(10, 30)
        healthcheck()
        print("You significantly lost health from not sleeping, your health is:", health)
        print("You are very tired, why didn't you go to sleep?")

    print("   *")


def cutscene():
    game_sleep(2)
    print("...")
    game_sleep(1)
    print("Its the alarm for the store!")
    game_sleep(2)
    print("oh no!")
    game_sleep(1)
    print("THE MAFIA BOSS IS ROBBING THE STORE!")
    game_sleep(1)
    print("QUICK!\nWE NEED TO ESCAPE!")
    game_sleep(1)


def escape():
    global sewers, health, secretending, explosives
    if free_escape_ticket == 1:
        print("your neighbor offered to drive you away from danger")
        prompt = "what is your plan? \n[1] Hide at the house \n[2] Hide in the sewers\n[3] Ride in your neighbor's truck to escape (SECRET ENDING) \n>"
    else:
        prompt = "what is your plan? \n[1] Hide at the house \n[2] Hide in the sewers \n>"

    while True:
        escape_tactic = game_input(prompt)
        if escape_tactic == "1":
            print("The Mafia Boss saw you!\nHe threw a grenade and blew up your house!\nyou died")
            game_sleep(1)
            game_over("You were caught while trying to hide.")
        elif escape_tactic == "2":
            sewers = 1
            break
        elif escape_tactic == "3" and free_escape_ticket == 1:
            secretending = 1
            break
        else:
            print("huh?")
            game_sleep(1)

    if sewers == 1:
        game_sleep(2)
        print("you escaped to the sewers")
        random_drown = random.randint(1, 5)
        if random_drown == 3:
            print("you fell into the sewage and got hurt")
            health -= random_drown * 3
            healthcheck()
        game_sleep(1)
        print("3RR0R\nPl4y3rScr1pts.D14l0gu3S3rv1c3:48\nI...\nERR0R...\nRebo0ting...\nRebOot fa1led.")
        print("Uns4nct10n3d m4nu4l 0verr1d3 r3qu3st3d.\nF1r3w4ll byp4ss3d, ov3rr1de 1n1t14t3d.")
        game_sleep(0.75)
        print("Error er r r or ERror Error Error Error Error Error Error Error Error Error Error Error Error Error ")
        game_sleep(0.5)
        print("Mafia Boss speaking, And up until now, you have been playing easy mode.\nLuckily for you, that's about to change.\ntime to die")
        game_sleep(1)
        shots = random.randint(1, 3)
        print("*The mafia boss took out his gun and shot you*")
        for _ in range(shots):
            print("*POW*")
            health -= random.randint(11, 25)
            healthcheck()
            game_sleep(shots - 0.5)
            print("health = ", health)
        for delay in [1.0, 0.9, 0.8, 0.7, 0.6, 0.5, 0.4, 0.3]:
            print("*Click*")
            game_sleep(delay)
        print("...\nshoot!\nI musta ran outa bullets there\nI guess its just me and you, crowbar versus", weaponthingy)
        game_sleep(2.5)
        for sound, dmg in [("ClinK", (5, 10)), ("cLang", (3, 7)), ("cRaSh", (5, 10)), ("BaNG", (7, 9)), ("SLaaM", (7, 9))]:
            print(sound)
            game_sleep(1)
            health -= random.randint(*dmg)
            healthcheck()
        print("you beat him and you are at :", health, "health")
        game_sleep(3)
        print("You...\nyou did it.\nThe Mafia Boss has been defeated.")
        print("you heard police sirens in the distance\nSomeone lowered a ladder, it looks safe to climb...")
        print("Outside, the remaining Villains have been arrested by the police\nthe Neighborhood has been restored.\nThe Story ends here.")
        game_sleep(2)
        os.system("cls" if os.name == "nt" else "clear")
        print("\nCongratulations.\n\nThank you for playing!")
        sys.exit()

    elif secretending == 1:
        game_sleep(0.5)
        print("you are in the truck")
        game_sleep(2)
        print("wait a second... What's that?\nyou saw a sign saying : DA MAFIA BOSS’S HOUSE, DO NOT ENTER!")
        while True:
            route = game_input("go to the house [1] or just keep driving [2] ")
            if route in ("1", "2"):
                break
            print("huh?")
        if route == "1":
            print("there are guards at the entrance")
            wut = game_input("Break in and try getting past the guards [1] or sneak in using stealth [2] ")
            if wut == "1":
                waves = random.randint(1, 3)
                guards = random.randint(3, 5)
                print(guards, "guards attacked you!")
                for _ in range(waves):
                    health -= waves * guards
                    healthcheck()
                    print("your health is :", health, "\n")
                    game_sleep(0.5)
                print("you managed to get rid of the guards\n")
                explosives = 1
            elif wut == "2":
                stealth_roll = random.randint(1, 5)
                if stealth_roll == 4:
                    print("some guards saw you and attacked you but you managed to escape them")
                    health -= stealth_roll * 3
                    healthcheck()
                    print("health :", health, "\n")
                print("you snuck into his house undetected\nLike a Boss\n")
                explosives = 1
            else:
                print("wut?\nyou died of mass errors and not cooperating with the system")
                game_over()
        else:
            print("*CRACK*\nGUNSHOT SOUND\nyou were killed")
            game_over()

    if explosives == 1:
        print("The Mafia Boss has a lot of explosives ...")
        game_sleep(1)
        if game_input("Light up the explosives [1] or get outa there [2] ") == "1":
            print("You put a 3 minute timer on the explosion, ran out and...\n...")
            sleeptime = 0.1
            while sleeptime < 1:
                print("Boom!")
                game_sleep(sleeptime)
                sleeptime += 0.1
            game_sleep(3)
            healthcheck()
            print("You...\nyou did it.\nThe Mafia Boss has been defeated.")
            print("Turns out, that he was in the house and there wasn't just guards there\nyou heard police sirens")
            print("Outside, the remaining Villains have been arrested by the police\nthe Neighborhood has been restored.\nThe Story ends here.")
            game_sleep(2)
            os.system("cls" if os.name == "nt" else "clear")
            print("\nCongratulations, more endings will be coming if you enjoyed this game.\n\nThank you for playing, this is version 2.0")
            sys.exit()
        else:
            print("A guard found you and shot you, you died")
            game_over()


def run_story():
    """Run the adventure while allowing section or full-story restarts."""
    sections = [
        ("Part 1", part1),
        ("Part 2", part2sleep),
        ("Part 3", part3breakinnight1),
        ("Part 4", part4basementventure),
        ("Part 5", part5store),
        ("Part 6", part6deathpizza),
        ("Cutscene", cutscene),
        ("Escape", escape),
    ]

    reset_game_state()
    startup()
    settings()

    index = 0
    while index < len(sections):
        section_name, section_function = sections[index]
        save_section_checkpoint()

        try:
            section_function()
            index += 1
        except RestartChoice:
            restore_game_state(section_checkpoint)
            print(f"\nRestarting {section_name}...\n")
            continue


if __name__ == "__main__":
    while True:
        try:
            run_story()
            print("\nThanks for playing David's Adventure!")
            break
        except RestartStory:
            print("\nRestarting the adventure from the beginning...\n")
            continue
        except QuitGame:
            print("\nThanks for playing. Goodbye!")
            break
        except KeyboardInterrupt:
            print("\n\nInterrupted. Thanks for playing. Goodbye!")
            break
        except EOFError:
            print("\n\nNo more input received. Thanks for playing. Goodbye!")
            break
