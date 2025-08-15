import random

ROCK = 0
PAPER = 1
SCISSORS = 2

# Read random seed to support testing (do not alter) and starting credits
seed = int(input())
# Set the seed for random
random.seed(int(seed))

# Type your code here.
Name_1 = input()
Name_1_WC = 0
Name_2 = input()
Name_2_WC = 0
RoundNumber = int(input())
RoundCount = 0
TieChecker = False


while RoundNumber <= 0:
    print("Rounds must be > 0")
    RoundNumber = int(input())
    
if RoundNumber > 0:
    print(Name_1, "vs", Name_2, "for", RoundNumber, "rounds")

while RoundCount != RoundNumber:
    
    Name1_Number = random.randint(0,2)
    #print("Name_1 Number is ", Name1_Number)

    Name2_Number = random.randint(0,2)
    #print("Name_2 Number is ", Name2_Number)

    if (Name1_Number == 0 and Name2_Number == 2) or (Name1_Number == 1 and Name2_Number == 0) or (Name1_Number == 2 and Name2_Number == 1):
        print(Name_1, "wins with", end = " ")
        if Name1_Number == 0:
            print("rock")
        if Name1_Number == 1:
            print("paper")
        if Name1_Number == 2:
            print("scissors")

        Name_1_WC += 1
            
        TieChecker = False
        
    if (Name2_Number == 0 and Name1_Number == 2) or (Name2_Number == 1 and Name1_Number == 0) or (Name2_Number == 2 and Name1_Number == 1):
        print(Name_2, "wins with", end = " ")
        if Name2_Number == 0:
            print("rock")
        if Name2_Number == 1:
            print("paper")
        if Name2_Number == 2:
            print("scissors")

        Name_2_WC += 1
            
        TieChecker = False
        
    if Name1_Number == Name2_Number:
        print("Tie")
        TieChecker = True
        
        #TieChecker Code
        while TieChecker == True:
            
            Name1_Number = random.randint(0,2)
            #print("Name_1 Number is ", Name1_Number)

            Name2_Number = random.randint(0,2)
            #print("Name_2 Number is ", Name2_Number)

            if (Name1_Number == 0 and Name2_Number == 2) or (Name1_Number == 1 and Name2_Number == 0) or (Name1_Number == 2 and Name2_Number == 1):
                print(Name_1, "wins with", end = " ")
                if Name1_Number == 0:
                        print("rock")
                if Name1_Number == 1:
                        print("paper")
                if Name1_Number == 2:
                        print("scissors")
            
                TieChecker = False

                Name_1_WC += 1
        
            if (Name2_Number == 0 and Name1_Number == 2) or (Name2_Number == 1 and Name1_Number == 0) or (Name2_Number == 2 and Name1_Number == 1):
                print(Name_2, "wins with", end = " ")
                if Name2_Number == 0:
                        print("rock")
                if Name2_Number == 1:
                        print("paper")
                if Name2_Number == 2:
                        print("scissors")
            
                TieChecker = False

                Name_2_WC += 1
        
            if Name1_Number == Name2_Number:
                print("Tie")
                TieChecker = True

    RoundCount += 1

print(Name_1, "wins", Name_1_WC, "and", Name_2, "wins", Name_2_WC)
    
        
