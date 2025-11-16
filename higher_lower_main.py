import sys 
import random
from higher_lower_ascii import ascii_art
from game_data import data


def main():

    def game_logic():

        # PRINT GAME LOGO AND INTRO
        print(ascii_art)
        print("WELCOME TO THE HIGHER/LOWER GAME!" + "\n"*2 + "*****************************" + "\n"*2)
        print(
            "HOW TO PLAY:\n"
            "- YOU WILL BE SHOWN TWO FOOTBALL PLAYERS: A AND B.\n"
            "- GUESS WHO HAS MORE INSTAGRAM FOLLOWERS BY TYPING 'A' OR 'B'.\n"
            "- IF YOU GUESS CORRECTLY, YOU EARN 1 POINT AND MOVE TO THE NEXT ROUND.\n"
            "- IF YOU GUESS WRONG, THE GAME ENDS AND YOUR FINAL SCORE IS SHOWN.\n"
            "- AFTER EACH CORRECT GUESS, THE WINNING PLAYER CONTINUES AND A NEW PLAYER APPEARS.\n\n"
            "TRY TO GET AS MANY POINTS AS POSSIBLE!"
        )

        # INITIALIZE GAME STATE VARIABLES
        game_lives = True
        points = 0

        # FORMAT PLAYER ACCOUNT DATA
        def format_data(account):
            """RETURN PLAYER DATA IN A PRINTABLE FORMAT"""
            account_name = account['Name']
            account_country = account['Place of birth']
            account_team = account['Team']
            return f"{account_name}, from {account_country}, who played for {account_team}."

        # CHECK IF THE USER'S GUESS IS CORRECT
        def check_answer(answer, a_follower_count, b_follower_count):
            """COMPARE FOLLOWER COUNTS AND CHECK USER GUESS"""
            if a_follower_count > b_follower_count:
                return answer == "a"
            else:
                return answer == "b"
            
        def restart_exit(play_again):
            if play_again in ["y","yes"]:
                game_logic()
            elif play_again in ["n","no"]:
                sys.exit()

            
        # GENERATE INITIAL PLAYER B
        account_b = random.choice(data)

        # MAIN GAME LOOP
        while game_lives:

            # PLAYER A BECOMES PREVIOUS B; GENERATE NEW PLAYER B
            account_a = account_b
            account_b = random.choice(data)

            # PREVENT SELECTING THE SAME PLAYER TWICE
            while account_a == account_b:
                account_b = random.choice(data)

            # DISPLAY PLAYER A AND PLAYER B
            print(f"A: {format_data(account_a)}\n")
            print("VS\n")
            print(f"B: {format_data(account_b)}\n")

            # ASK USER FOR A GUESS
            answer = input("WHO HAS MORE FOLLOWERS? TYPE A OR B:\n").strip().lower()

            # CLEAR SCREEN AND PRINT LOGO AGAIN
            print("\n" * 20)
            print(ascii_art)

            # RETRIEVE FOLLOWER COUNTS
            a_follower_count = account_a['followers']
            b_follower_count = account_b['followers']

            # CHECK IF USER GUESS IS CORRECT
            is_correct = check_answer(answer, a_follower_count, b_follower_count)

            # GIVE FEEDBACK AND UPDATE SCORE
            if is_correct:
                points += 1
                print(f"YOU ARE CORRECT! CURRENT SCORE: {points}")
                if points == 9:
                    print(f"YOU WIN !! YOU REALLY KNOW BALL! YOU SCORED ALL POINTS!\n")
                    play_again =  input("DO YOU WANT TO PLAY AGAIN? \n TYPE Y FOR YES OR N FOR NO.")
                    while True:
                        if play_again not in ["y","yes","n","no"]:
                            print("Please type Y for Yes or N for No!")
                            play_again = input().strip().lower()   # GET NEW INPUT
                            continue
                        restart_exit(play_again)
                        break
            else:
                print(f"SORRY THAT IS WRONG. FINAL SCORE: {points}")
                game_lives = False
                play_again =  input("DO YOU WANT TO PLAY AGAIN?\n TYPE Y FOR YES OR N FOR NO.")
                while True:
                    if play_again not in ["y","yes","n","no"]:
                        print("Please type Y for Yes or N for No!")
                        play_again = input().strip().lower()   # GET NEW INPUT
                        continue
                    restart_exit(play_again)
                    break
    game_logic()
main()