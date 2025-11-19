#Christian D
# This text adventure simulates the Oregon trail. It is my own take on the game of the same name, which I've actually never played myself.


import random
money = 120
readyToGo = False
numEvents=5
sicknessWeight = 1
numPeople = 0
numRations = 0
numRope = 0
numMedicine = 0
numWheels = 0
def event1():
    global numEvents
    print("Along the road, one of the wheels snags on a fallen branch and snaps off. A small piece of the wheel is missing and it could use a replacement: ")
    userinput = input("Use an extra wheel? (Y/N): ")
    if validateinput(userinput) and int(numWheels) > 0:
        print("The replacement wheel works like a charm. Without much effort, the cart is back in working order.")
    else:
        print("Luckily, the fractured wheel still allows the cart to move, but this will significantly slow down your journey. ")
        numEvents+=2

def event2():
    global numEvents
    global numRations
    print("Along the road, your caravan finds a small grove of beautiful trees. If you stopped to pick some of the fruit, the fruit could supplement your rations.")
    userinput = input("Stop to pick the fruit? (Y/N): ")
    if validateinput(userinput):
        print("Your caravan stops to pick the fruit. It takes some time, but eventually your caravan amasses a hefty amount of food for the journey ahead.")
        numEvents+=1
        numRations+=10
    else:
        print("The road to Oregon is too dangerous to spend time here. Your caravan continues without stopping.")

def event3():
    global numRope
    global sicknessWeight
    print("Along the road, a part of the tarp snaps off the caravan. Nobody notices at first, but when the cold night falls, it becomes very obvious. However, the tarp could be tied down with some rope.")
    userinput = input("Use rope to tie down the tarp? (Y/N): ")
    if validateinput(userinput) and int(numRope > 0):
        print("You use the rope to tie down the tarp. Hopefully nothing else goes wrong along the road.")
        numRope-=1
    else:
        print("A cold draft permeates the wagon. You hope nobody winds up sick in the morning.")
        sicknessWeight+=10

def event4():
    global numEvents
    global numRope
    global numWheels
    global playAgain
    print("When crossing through some steep hills, you notice one particularly flat hill that could make for an effective shortcut compared to crossing through the nearby valley. However, guiding the wagon up the hill could prove dangerous.")
    userinput = input("Bring the wagon up the hill? If no, the wagon will move through the safer, but slower valley (Y/N): ")
    if validateinput(userinput):
        if random.randint(1,2)==1:
            print("The wagon moves through the hills without any issue. What a relief!")
            numEvents-=2
        else:
            userInput = input("The wagon seems to move normally at first, but eventually one of the ropes tying the horses to the wagon snaps, causing the wagon to roll down the hill and slam into a tree.\nRepairing the wagon will take 2 rope and a spare wheel. If the wagon cannot be repaired, you will surely perish.\nDo you repair the wagon using 2 rope and 1 wheel? (Y/N): ")
            if validateinput(userinput) and numRope>1 and numWheels >0:
                print("The repairs go surprisingly smoothly. This time, you decide to go with the safer valley.")
                numRope-=2
                numWheels-=1
            else:
                gameover(numEvents, playAgain)
    else:
        print("You commend yourself for taking the safer choice. Why risk the lives of those in your caravan just to move a little faster?")
def event5():
    global numEvents
    global numWheels
    global numRope
    print("Along the road, your caravan finds an abandoned wagon, a grim reminder of the perils that await those on the trail.")
    userinput = input("Stop to scavenge materials? (Y/N): ")
    if validateinput(userinput):
        print("Your caravan stops to scavenge materials from the abandoned wagon. A spare wheel and some rope that you found could come in handy later.")
        numEvents+=1
        numRope+=1
        numWheels+=1
    else:
        print("You leave the abandoned wagon as it is. It's best to not disturb the dead anyway.")



def foodevent():
    global numRations
    global numPeople
    global sicknessWeight
    print("Throughout the day, each person in your caravan eats a ration.")
    numRations -= int(numPeople)
    if(numRations < 0):
        numRations = 0
        print("You don't have enough rations for everyone in your caravan. Expect people to become sick if they don't get food soon.")
        sicknessWeight+=20


def validateinput(userInput):
    if userInput.upper() == "Y":
        return True
    else:
        return False

def sicknessevent():
    global numMedicine
    global sicknessWeight
    print("After some time, a few people in your caravan become very ill. If those in your caravan do not get medicine, they will almost certainly die.")
    userInput = input("Use medicine? (Y/N): ")
    if validateinput(userInput) and int(numMedicine) > 0:
        numMedicine-=1
        print("You administer some herbal remedies to the sick people in your caravan. They seem alright for now.")
        sicknessWeight-=10
        if sicknessWeight < 0:
            sicknessWeight=0
    else:
        print("You continue onward without giving the sick the medicine they need. Perhaps they will recover on their own...")
        if(random.randint(1,2)==1):
            gameover()
        else:
            print("In the morning, the sick seem to be doing a little better. However, next time you may not be so lucky.")
def gameover():
    global numEvents
    global playAgain
    print("Your caravan has perished. "+name+" had "+str(numEvents)+" events left before reaching Oregon.")
    playAgain = input("Would you like to play again? (Y/N): ")
    if validateinput(playAgain):
        playAgain = True
    else:
        playAgain = False

playAgain = True
while playAgain:
    money = 120
    readyToGo = False
    numEvents=5
    sicknessWeight = 1
    numPeople = 0
    numRations = 0
    numRope = 0
    numMedicine = 0
    numWheels = 0
    print("Welcome to the Oregon Trail")
    name = input("What is your name: ")
    print("Prepare for a long journey, " + name+"!")
    numPeople = int(input("How many people are you taking to Oregon? This will effect the amount of food needed each day: "))
    if(numPeople <= 0):
        numPeople = 1
        print("At least one person must go to Oregon. You decide to go alone.")
    print("You have $"+str(money)+ " to spend on necessities for the road ahead.")
    while not readyToGo:
        numRations = int(input("Rations: $1\nWithout any mishaps, it takes 5 days to reach Oregon, and each person will eat 1 ration daily\nHow many rations are you taking with you? "))
        money -= int(numRations)
        print("Current balance: "+str(money))
        numRope = int(input("Rope: $5\nRope is used for making swift repairs on the road. If anything breaks, rope will be needed to fix it\nHow much rope do you want to take with you? "))
        money -= int(numRope)*5
        print("Current balance: "+str(money))
        numMedicine = int(input("Medicine: $10\nMedicine is used to combat the harsh conditions of the trail. Many mishaps and injuries along the trail can cause devastating diseases. \nHow much medicine do you want to take with you? "))
        money -= int(numMedicine)*10
        print("Current balance: "+str(money))
        numWheels = int(input("Wheels: $15: Spare wheels are a necessity if any wheels break on the road.\nHow many spare wheels do you want to take with you? "))
        money -= int(numWheels)*15
        print("Current balance: "+str(money))
        if money < 0:
            print("Sorry, you don't have enough money to afford everything you bought: ")
            money = 120
        else:
            print("You decided to bring:\n"+str(numRations)+" rations\n"+str(numRope)+" rope\n"+str(numMedicine)+" medicine\n"+str(numWheels)+" wheels\n")
            userInput = input("Are you ready to go? (Y/N): ")
            if userInput.upper() == "Y":
                readyToGo = True
            else:
                readyToGo = False
                money = 120
    while numEvents > 0:
        print("Your caravan moves along. You prepare yourself for the rest of the journey.")
        randomNum = random.randint(0, 100+sicknessWeight)
        if randomNum > 100:
            sicknessevent()
        else:
            randomNum = random.randint(1, 5)
            if randomNum == 1:
                event1()
            elif randomNum == 2:
                event2()
            elif(randomNum == 3):
                event3()
            elif(randomNum == 4):
                event4()
            elif(randomNum == 5):
                event5()
        numEvents -= 1
        foodevent()
    print("You and your caravan made it to Oregon! Congratulations, "+name+"!")
    userInput = input("Would you like to play again? (Y/N): ")
    if validateinput(userInput):
        playAgain = True
    else:
        playAgain = False











