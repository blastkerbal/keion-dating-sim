#!/usr/bin/env python3
"""
K-On! ~ Light Music Hearts ~
A FULL-SIZED TEXT-BASED VISUAL NOVEL
21 story days + prologue + epilogue
Branching narrative with deep character arcs
Fewer, more meaningful choices that shape the entire story
Rich, novel-style writing with internal monologue, scene descriptions, and canon K-On vibes
No repetitive grinding — every day is a new chapter in the club's journey toward the Cultural Festival concert

You are the new rhythm guitarist. The Light Music Club must perform and impress the student council,
or they will be disbanded forever. Along the way, you grow close to five very different girls...
and one of them will capture your heart.

Made as a complete visual novel experience in pure Python.
"""

import time
import random
import sys

# ====================== TITLE SCREEN ======================
print(r"""
=============+=+=----------------------------------------------------========++++++++*******+=-:=++=
**++++++++++++-=-------------------================-===================+++++++++**********#*+=-:=++=
=============+-=-------------------------------------------=----===========+++++++********#*+=-:=++=
=========----+---------------------------:::::**+***#**************--========++++++*******#*+=-:=++=
======-------++++++++++=+=======++=--:::::******************************=====++++++*******#*+=-:=++=
-------------=---------------------::::###********#************************==++++++*******#*+=-:=++=
-------------------------------:---:*###***##****#***************************++++++*******#*+=-:=++=
-------------------------------:::+#%%#**##*****##*****************************++++*******#*+=-:=++=
-----------:-.:::-::---:::::::---#%%%%*#%#*****%%********************************+++******#*+=-:=*+=
-------:--::-...+=::+::::::::::+%%%%%###%*****##%*******#*********************************#*+=-:=*+=
***+*++*=::+....::...-::::::::##%%%%%%%%#****##%#*******##*********#*************++*+*****#*+=-:=*+=
#***##**...:.....:...*=======#%#%%%%%%%#*****##-#********#**********#*************++#######*+=-:=*+=
++++++*::............:++++++#%##%%%%%*#*****##--*********##**********#*#**********+++##%%#**+=-:=*+=
++**++*....=.....:....*****%%%%%%%%%%%#-****#---**********%***********#************+++#%##**+=-:=*+=
++++++*....*..........****#%#%%%%%%%%%**+***--:-**********#**#**********#*******#***++*%##**+--:=*+=
***+:.*....=..........:***%%#%%%%%%%%%****+*:..-***=******#%*-**********#********+***++%###*+--:=++=
+++=..=..........-.....**#%%%%#%%%%%%#*****-...:#**=+******#*=--*********%*******#***+*+##**+--:=++=
+++:..:..........=.....-*#%%%%%%%%%+##****...=..=**--*******#*..-********************+*+##**+--:=++=
+++.........:....=:.....#%%%%%%%%%%%#:****.....=***-:-******#*..:==****************+**+**+**+--:=++=
***:..=.....+....-:.....:%%%%%%%%%%#%**.*........:**..-*******.=..::**************#*****+#**+--:=++=
###...-....:=....--......#%%%#%%%%%%%****.........**..:.*****#:......+************#+****+*+*+--:=++=
##+...-....-+:...........+%%%%%%%%%%%***:....-+..:.*.....*****-.-:.#+:.***********#****+++**+--:=++=
##=...-*..................#%#%%%%%#%%***..+@@%*%%.:::.....:****::%%%%@@#**********#**+#++#+*+--:=++=
##+...-=..............::==*#%%%%%%%%%#**.@%::+%@+#:.-.......:**.-:%@%-:%@#********#***#+**+*+--:=++=
###...:...............-.:.:#%###%%%%%%**%%:.@@@=.*............:*.%@%..#.-@##**#***#****+++*+*--:=++=
###...................-........-%%%#%#**%:.#@@@@@%..............-@@@@@@:.#*#**#***#*****++**++-:=++=
##*.............:.....-=........#%###%#+::.#@%@@@%..............-@@@@%@:.*.+**#**##****#+%**+++-=++=
##:.........=.:.......---*......#%**#%%+....@%++*#...............-*+*%#....+*#*#*%#****#++**+---*++=
##.......::........:..-=:-.....=%#****#+.....+%%%::...............#%%......+#****#******++#*+--:=++=
##-...............=:.::........#%******+................::.................#****%#******++**+--:=++=
##+............................#%*******:...::..........:..................**#**##******+++*+=-:=++=
##*::............-:............-%********...:......................::.....:*****##******+++%+=-:=++=
###-..:::::::::..:::...::::::::%%#*******.....:::............::::::.......:*****##******+++#+=-:=++=
#***:::::::::::.=:::::::::::::+#%*%#******:::::::::::::-%%#:.::::::::::::::*#***#********++**=-:=+==
****+::::::::::.::::::::::::::##%*%%%%#****=:::::::::..#%%%*::::::::::::::#*****#********++#*=-:====
*****=:::::::::::::::::::::::###%######%#****::::::::::*+++#:::::::::::::###****#******#**+#+=-:=+==
******-:::::::::::::::::::::*####%%%%###%%%***::::::::-+++++::::::::::::#%#***********%*+++*+=-:====
*******--::::::::::::::::::--####%%#%#####%#%**::::::::++++*::::::::::##%%%***********#+++**+=-:====
*******%--::::::::::::::::--*####%###%#####%%%*=--:::::::::::::::::#%%%#%%#**********#%+++#*#=-:====
*******%%=------------------#########%%######%%=+-=+-::::::::::=+%%%%%%%+#***********%%++*#*+=-:====
*******%%===+=-------------*######%###########%%*=--=-=+:::+--::#%%%%%%*+*********#**%%*+##*+=-:====
*******#%*====------------########%###########%%%#-=-------::::.*%%%%%+++*********#*+%%*%##*+=-:=+==
********%%===+==========-#########%###%#######%%##*==*-::::::-...##%%****#*******%%**%%%%##**=-:=+==
*********%%=============##########%####%#######%###-:::+::::+.+..#%#######******###*#%%%###**=-:+===
===+++***%%%===========%##%%%%%%%%%%##%%%%%%%%%#%#%%::::.+::.=::.##%##%*******#**##*###%###**=-:+=-=
*******###%%%===*====*#%%%%%%%%%%%%%%%##%%%%%%##%%%%#:::::=+:::::##%%##%%#***#####*%%%%%%##**=-:++-=
#######++*#%%=======###%%%%%%%%%#%%%%%%#%%%%%%##%%%%%#:::++++*:::#%%%%%%%%%##############%%+*=--++-=
+++**+++++*%%%=====####%%%%%%%%%%%%%%%%#%%%%%%%%%%%%%%**-++++++-:#%%%#%%%%%%####%########%###+=+++-=
++*********%%%%+++%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%-++*+*+++:#%%%%%%%%%%%#%##########%###==+*=-=
++***+**+**%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%*++++#++++%%%%%%%%%%%%%###########%*###+==*+=
++*****++**+%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%+++++##+*++%%%%%%%%%%%%%###%#######**####-=+*
+++********+%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%++*++##*+*+%%%%%%%%%%%%%%%########%**###%#+:-
++***+*****+*%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%#++#++*##++++%%%%%%%%%%%%%%%######%%**####%%#:
++***+*****+***%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%*+*++*-+***+%%%%%%%%%%%%%%%%#####%%**#####%%#
++*********+******%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%#*****-****%%%%%%%%%%%%%%%%######%%**#######%
""")
print("Sakuragaoka High School, Spring Term.")
print("The cherry blossoms have just begun to fall.")
print("You transferred in last week... and somehow ended up in the Light Music Club.")
print("They need one last member to survive the Cultural Festival performance.")
print("Otherwise... the club will be disbanded forever.")
print("\nThis is their story. And yours.\n")

player_name = input("Enter your name (the new rhythm guitarist): ").strip()
if not player_name:
    player_name = "Haruki"

print(f"\nWelcome, {player_name}. The club is waiting...\n")
time.sleep(2.5)

# ====================== GAME DATA ======================
girls = ["Yui", "Mio", "Ritsu", "Mugi", "Azusa"]
affection = {girl: 20 for girl in girls}
story_flags = {
    "yui_motivation_unlocked": False,
    "mio_stage_fright_resolved": False,
    "ritsu_leadership_confirmed": False,
    "mugi_family_secret": False,
    "azusa_kouhai_respect": False,
    "band_crisis_day": 0,
    "festival_outcome": 0,  # 0=bad, 1=okay, 2=great
    "route": None           # will be set to the chosen girl at the end
}
band_progress = 35
current_day = 0
MAX_DAYS = 22  # prologue + 21 days

def slow_print(text, delay=0.03):
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()

def scene_header(scene_name):
    print("\n" + "═" * 80)
    print(f"          {scene_name.upper()}          ")
    print("═" * 80)

def print_status():
    print("\n" + "─" * 80)
    print(f"DAY {current_day} | BAND STRENGTH: {'█' * (band_progress // 8)}{' ' * (12 - band_progress // 8)} {band_progress}/100")
    print("AFFection:")
    for g, a in affection.items():
        hearts = "♥" * (a // 12)
        extra = " 💖" if a >= 75 else ""
        print(f"   {g:8} │ {hearts}{extra} ({a})")
    print("─" * 80)

# ====================== PROLOGUE ======================
def prologue():
    global current_day
    current_day = 0
    scene_header("PROLOGUE - FIRST MEETING")
    slow_print("The old music club room smells like dust, instant coffee, and cheap tea.")
    slow_print(f"You slide open the door. Five girls turn to look at you.")
    slow_print("Yui Hirasawa — messy hair, bright eyes, guitar in lap.")
    slow_print("Mio Akiyama — long black hair, already blushing.")
    slow_print("Ritsu Tainaka — drumsticks spinning, huge grin.")
    slow_print("Tsumugi Kotobuki — gentle smile, teapot in hand.")
    slow_print("Azusa Nakano — petite, serious expression, rhythm guitar ready.")
    slow_print(f"\nRitsu: 'Hey! You must be the new rhythm guitarist {player_name}!'")
    slow_print("Mio: 'P-please take care of us...'")
    slow_print("Yui: 'Yay! Now we have six members! We won't get disbanded!'")
    slow_print("Mugi: 'Welcome~ Would you like some tea and cake?'")
    slow_print("Azusa: 'Senpai... please help us practice seriously.'")
    slow_print("\nThe student council gave them one month. One performance at the Cultural Festival.")
    slow_print("If the crowd loves them... the club stays. If not...")
    affection["Yui"] += 5
    affection["Ritsu"] += 3
    print_status()
    input("\nPress Enter to begin Chapter 1...")

# ====================== DAILY STORY CHAPTERS ======================
def day_1():
    global band_progress
    scene_header("DAY 1 - FIRST REHEARSAL")
    slow_print("The club room is alive with noise. Yui is trying to play 'Fuwa Fuwa Time' but keeps forgetting the chords.")
    slow_print("You pick up your rhythm guitar and gently play along, covering her mistakes.")
    slow_print("Yui looks at you with sparkling eyes.")
    slow_print("Yui: 'Senpai... you're really good! It feels easier when you play with me.'")
    affection["Yui"] += 8
    band_progress += 9
    slow_print("\nMio watches nervously from the corner, fingers trembling on her bass.")
    slow_print("Ritsu: 'Come on Mio! We need your bass or it sounds empty!'")
    slow_print("You give Mio an encouraging nod. She manages a small smile.")
    affection["Mio"] += 6
    slow_print("\nAfter practice, Mugi serves expensive European tea and cake.")
    slow_print("Mugi: 'I hope you like it. I baked it this morning thinking about our new member~'")
    affection["Mugi"] += 5
    print_status()

def day_3():
    global band_progress
    scene_header("DAY 3 - YUI'S DOUBT")
    slow_print("Yui is unusually quiet today. She sits in the corner, guitar unplugged.")
    slow_print("Yui: 'Senpai... I keep messing up. Maybe I'm not cut out for this band...'")
    slow_print("This is the moment her motivation arc begins.")
    choice = input("\n1. 'Everyone starts somewhere. I'll practice with you every day.'\n2. 'You're the soul of this band. We need your energy.'\nChoose (1 or 2): ")
    if choice == "1":
        slow_print("Yui's face lights up. She hugs her guitar tightly.")
        slow_print("Yui: 'Then... let's do it together!'")
        affection["Yui"] += 18
        story_flags["yui_motivation_unlocked"] = True
    else:
        slow_print("Yui smiles softly.")
        affection["Yui"] += 12
    band_progress += 10
    slow_print("\nLater, Ritsu starts a prank on Mio. You help diffuse it.")
    affection["Ritsu"] += 7

def day_5():
    global band_progress
    scene_header("DAY 5 - MIO'S FEAR")
    slow_print("Mio has been avoiding full run-throughs. Her stage fright is getting worse.")
    slow_print("Mio: 'I... I can't do this in front of the whole school... I'll freeze...'")
    slow_print("You sit beside her on the old couch.")
    choice = input("\n1. 'I'll stand right next to you on stage. You won't be alone.'\n2. 'Your bass is the heart of every song. The crowd will love you.'\nChoose: ")
    if choice == "1":
        slow_print("Mio leans against your shoulder for a second, then pulls away blushing.")
        slow_print("Mio: 'Thank you... I think I can try.'")
        affection["Mio"] += 20
        story_flags["mio_stage_fright_resolved"] = True
    else:
        affection["Mio"] += 13
    band_progress += 11

def day_7():
    global band_progress
    scene_header("DAY 7 - RITSU'S BURDEN")
    slow_print("Ritsu has been acting extra loud, but you notice the cracks.")
    slow_print("After everyone leaves, she stays behind.")
    slow_print("Ritsu: 'Being president is hard... What if we fail and it's my fault?'")
    choice = input("\n1. 'You're an amazing leader. The club wouldn't exist without you.'\n2. 'Let's carry this together.'\nChoose: ")
    if choice == "1":
        slow_print("Ritsu punches your arm lightly, eyes shiny.")
        slow_print("Ritsu: 'Heh... thanks, idiot.'")
        affection["Ritsu"] += 19
        story_flags["ritsu_leadership_confirmed"] = True
    else:
        affection["Ritsu"] += 14
    band_progress += 12

def day_9():
    global band_progress
    scene_header("DAY 9 - MUGI'S VILLA")
    slow_print("Mugi invites the whole club to her family's private villa for a 'practice retreat'.")
    slow_print("Only you and Mugi end up staying late on the balcony under the stars.")
    slow_print("Mugi: 'Sometimes I wonder if people only like me because of my money...'")
    choice = input("\n1. 'I like you because you're kind and you make everyone feel at home.'\n2. 'I'd like to spend more time with just you.'\nChoose: ")
    if choice == "1":
        affection["Mugi"] += 17
    else:
        affection["Mugi"] += 22
        story_flags["mugi_family_secret"] = True
    slow_print("Mugi smiles warmly. The night feels special.")
    band_progress += 8

def day_11():
    global band_progress
    scene_header("DAY 11 - AZUSA'S CHALLENGE")
    slow_print("Azusa corners you after practice.")
    slow_print("Azusa: 'Senpai... do you see me as just a cute underclassman, or as a real musician?'")
    choice = input("\n1. 'You're incredibly talented and I respect you as an equal.'\n2. 'I see both. You're cute AND talented.'\nChoose: ")
    if choice == "1":
        affection["Azusa"] += 21
        story_flags["azusa_kouhai_respect"] = True
    else:
        affection["Azusa"] += 15
    slow_print("Azusa nods, satisfied for now.")

def day_13():
    global band_progress
    scene_header("DAY 13 - THE GREAT AMP CRISIS")
    slow_print("The old amplifiers finally die. No money for new ones.")
    slow_print("The club is in panic. This could be the end.")
    slow_print("You suggest an emergency street performance at the school gate to raise funds.")
    slow_print("The girls look at you with renewed hope.")
    story_flags["band_crisis_day"] = 13
    band_progress += 22
    for g in girls:
        affection[g] += 7

def day_16():
    global band_progress
    scene_header("DAY 16 - LATE NIGHT PRACTICE")
    slow_print("The club stays until midnight. Everyone is exhausted but happy.")
    slow_print("You share snacks and talk about what the band means to each of them.")
    slow_print("This is where bonds become real.")
    for g in girls:
        affection[g] += 9
    band_progress += 15

def day_18():
    global band_progress
    scene_header("DAY 18 - FINAL WEEK")
    slow_print("Only three days until the Cultural Festival.")
    slow_print("The girls have grown so much... thanks to you.")
    slow_print("One girl in particular keeps appearing in your thoughts.")
    band_progress += 14

def day_20():
    global band_progress
    scene_header("DAY 20 - DRESS REHEARSAL")
    slow_print("The final run-through before the big day.")
    slow_print("Everything clicks. The song sounds alive.")
    band_progress += 18
    if band_progress >= 75:
        slow_print("The club is ready.")

# ====================== MAIN STORY LOOP ======================
def main_story():
    global current_day, band_progress
    prologue()

    day_functions = [None, day_1, None, day_3, None, day_5, None, day_7, None, day_9, None, day_11, None, day_13, None, None, day_16, None, day_18, None, day_20, None]

    for current_day in range(1, MAX_DAYS):
        print_status()

        if current_day < len(day_functions) and day_functions[current_day]:
            day_functions[current_day]()
        else:
            # Filler days with lighter narrative
            scene_header(f"DAY {current_day} - ORDINARY CLUB LIFE")
            slow_print(random.choice([
                "The girls practice 'Don't Say 'Lazy''. Ritsu keeps speeding up on purpose.",
                "Mugi brings a mountain of cakes. Practice becomes a tea party.",
                "Azusa scolds Yui, who hides behind you for protection.",
                "Mio quietly shows you new lyrics she wrote.",
                "Everyone laughs together. The room feels like home."
            ]))
            band_progress += random.randint(5, 9)
            for g in girls:
                affection[g] += 4

        # Occasional private moment — only ONE per few days, very story-focused
        if current_day in [2, 4, 8, 10, 14, 17, 19]:
            print("\n💬 The club room empties... one girl stays behind.")
            print("Who do you stay and talk with today?")
            for i, g in enumerate(girls, 1):
                print(f"{i}. {g}")
            try:
                pick = int(input("Choose (1-5): ")) - 1
                chosen = girls[pick]
            except:
                chosen = random.choice(girls)

            scene_header(f"PRIVATE MOMENT - {chosen.upper()}")
            slow_print(f"You and {chosen} are alone in the golden afternoon light.")

            if chosen == "Yui":
                slow_print("Yui: 'Senpai... thanks for always helping me remember the chords.'")
                slow_print("She strums a soft melody just for you.")
                affection["Yui"] += 12
            elif chosen == "Mio":
                slow_print("Mio: 'I used to hate performing... but having you here makes it different.'")
                affection["Mio"] += 13
            elif chosen == "Ritsu":
                slow_print("Ritsu: 'You're the only one who gets my jokes AND my stress. Thanks.'")
                affection["Ritsu"] += 11
            elif chosen == "Mugi":
                slow_print("Mugi: 'If we survive the festival... I'd love to take you to my villa again. Just us.'")
                affection["Mugi"] += 15
            elif chosen == "Azusa":
                slow_print("Azusa: 'Senpai... I want to keep making music with you even after we graduate.'")
                affection["Azusa"] += 14

        # Cap values
        for g in girls:
            if affection[g] > 100:
                affection[g] = 100
        if band_progress > 100:
            band_progress = 100

        input("\nPress Enter to continue to the next day...")

# ====================== FINALE ======================
def finale():
    global band_progress
    scene_header("CULTURAL FESTIVAL - THE BIG DAY")
    print_status()

    slow_print("The auditorium is packed. Hundreds of students wait.")
    slow_print("The Light Music Club steps onto the stage.")
    slow_print("Yui waves excitedly. Mio looks pale but determined.")
    slow_print("Ritsu counts off. Mugi smiles serenely. Azusa nods at you.")

    if band_progress >= 85:
        slow_print("The performance is flawless. The crowd goes wild!")
        story_flags["festival_outcome"] = 2
    elif band_progress >= 65:
        slow_print("The performance is strong. The crowd cheers loudly.")
        story_flags["festival_outcome"] = 1
    else:
        slow_print("The performance has mistakes... but the heart is there.")
        story_flags["festival_outcome"] = 0

    slow_print("\nAfter the last note, the applause is deafening.")
    slow_print("The club is safe. You did it.")

    # Choose the girl whose heart you captured
    max_aff = max(affection.values())
    candidates = [g for g, a in affection.items() if a >= 70]

    if not candidates:
        candidates = girls

    print("\nUnder the stage lights, one girl stands out more than the rest...")
    for i, g in enumerate(candidates, 1):
        print(f"{i}. {g}")
    try:
        pick = int(input("Who has your heart? ")) - 1
        chosen = candidates[pick]
    except:
        chosen = candidates[0]

    story_flags["route"] = chosen

    scene_header("CONFESSION")
    slow_print(f"You pull {chosen} aside behind the curtains.")

    final_aff = affection[chosen]

    if final_aff < 50:
        slow_print(f"{chosen}: 'Thank you for everything... Let's stay friends and keep playing music together.'")
        slow_print("FRIENDSHIP ENDING")
    elif final_aff < 75:
        slow_print(f"{chosen} blushes deeply.")
        slow_print(f"{chosen}: 'I... I like you too. A lot.'")
        slow_print("SWEET DATING ENDING")
    else:
        slow_print(f"💖 TRUE LOVE ENDING - {chosen} 💖")
        if chosen == "Yui":
            slow_print("Yui tackles you into a hug: 'Senpai! I love you more than guitar and melon bread combined!'")
            slow_print("You two become the heart of every future performance.")
        elif chosen == "Mio":
            slow_print("Mio hides her face in your chest: 'I love you... you made me brave enough to stand on stage.'")
            slow_print("She writes a secret love song that only the two of you know.")
        elif chosen == "Ritsu":
            slow_print("Ritsu punches your arm then kisses you: 'Took you long enough, dummy! I love you!'")
            slow_print("Life with her will never be quiet again.")
        elif chosen == "Mugi":
            slow_print("Mugi smiles serenely: 'I've loved you since the day you joined. My villa is ours whenever you want.'")
            slow_print("Luxury dates and private concerts become your new normal.")
        elif chosen == "Azusa":
            slow_print("Azusa hugs you tightly: 'Senpai... I love you. Let's keep making music forever.'")
            slow_print("She becomes the next club president. You two guide the next generation.")

    slow_print("\n" + "═" * 80)
    slow_print("The Light Music Club lives on.")
    slow_print("And so does your story with the Keions.")
    slow_print("Thank you for playing this Keion game lol")
    slow_print("Every choice mattered. Every day was a chapter.")
    slow_print("Replay to pursue a different girl and unlock alternate scenes!")
    slow_print("═" * 80)

# ====================== START GAME ======================
if __name__ == "__main__":
    main_story()
    finale()
    print("\nGame complete. Thank you for experiencing K-On! Light Music Hearts ❤️")
