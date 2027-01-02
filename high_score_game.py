import random
def game():
    print("you are playing a game....")
    score = random.randint(1,100)
    with open("coding_from_zero/hiscore.txt")as f:
        hiscore = f.read()
        if(hiscore!=""):
            hiscore = int(hiscore)
        else:
            hiscore = 0
    print("your score: ", score)
    if(score>hiscore):
        with open("coding_from_zero/hiscore.txt","w") as f:
            f.write(str(score))

game()



