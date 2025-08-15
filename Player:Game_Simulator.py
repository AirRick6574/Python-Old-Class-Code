import random



#----------------PreMain---------
TeamList = []

#Starting Intro + Gathers Amounts of Rounds to be done
Roundcounter = input("\n--------------------------Tournament Game Simulator---------------------------- \n\nHow many Rounds Would you like??: \n")

#---------Definitions--------------
def CreateTeams():

    #Checks if Player Wants to individually name each team
    if input("\nWould you like to individually name each one the teams? \n").lower() in ["yes", "y"]:
        for i in range((int(input("\nHow many Teams would you like?? : \n")))):
            TeamList.append((["Team " + input('\nTeam Name: \n')], [0]))
        
        #Print Team Names When Done
        print("------------------------Our Teams------------------------")

        for i in range(len(TeamList)):
            print(TeamList[i][0]) #Remember to change this so only the string is printed, not the element

        
        #Returns Teamlist as list of elements with sublists being team name and points assigned
        return TeamList


    else:
        for i in range((int(input('\nHow many Teams: \n')))):

            TeamList.append(([f"Team {chr(i+97).upper()}"], [0]))

        #Print Team Names When Done
        print("------------------------The Teams------------------------")
            
        for i in range(len(TeamList)):
            print(TeamList[i][0]) #Remember to change this so only the string is printed, not the element

        #Returns Teamlist as list of elements with sublists being team name and points assigned
        return TeamList


def FirstPairing(OG_List):
    #Intializes Variables (Pairing List as an empty list of Sublists with the count being from even amount of teams divided by 2)
    #PairingList = [[] for _ in range(len(OG_List)//2)] 
    
    global AutoWinner
    PairingList = []
    AutoWinner = []
    #print(OG_List)
    #Checks list to see if teamcount is uneven
    if (len(OG_List) % 2) != 0:
        print("\n----------------List is Uneven-------------")
        #Append Random Player to Become a Winner
        RandomPlayerNumber = random.randint(0, len(OG_List)-1)
        AutoWinner.append(OG_List[RandomPlayerNumber])

        #Remove Player from List:
        OG_List.remove(OG_List[RandomPlayerNumber])  

        #Print Winner
        UpdatePoints(AutoWinner)
        print(f"Auto Winner: {AutoWinner[0][0][0]}\n")
        
    
    #Begans Sort but checks first to see if list is uneven 
    while len(OG_List) >= 2:
        
        #Selects two random teams and removes them from OG list
        Team1 = [OG_List.pop(random.randint(0, len(OG_List)-1))]
        Team2 = [OG_List.pop(random.randint(0, len(OG_List)-1))]


        PairedList = [Team1, Team2]
        PairingList.extend([PairedList])

        #Puts Teams together to compete
        #print(f"team 1: {Team1}")#Debug Code
        #print(f"team 2: {Team2}")#debug Code
        #print(f"PairedList: {PairedList}")#debug code   
        #print(f"PairingList: {PairingList}")#debug code
        #print(range(len(OG_List)))

    return PairingList
      
def PresentTeams():
    #Prints out the teams that are in the pairing list
    print("------------------------Pairing List------------------------")
    for i in range(len(PairingList)):
        print(f"Pairing {i+1}: {PairingList[i][0][0][0][0]} vs {PairingList[i][1][0][0][0]}")

        """Jesus christ, I made this overly complicated
        PairingList[0] → first match
        [0] → first team
        [0] → unwraps list to get the tuple: (['Team e'], [0])
        [0] → gets the team name list: ['Team e']
        [0] → finally gets the string: 'Team e'
        """
    
    #Checks if there is an auto winner and prints them out
    if AutoWinner:
       print(f"\nAuto Winner: {AutoWinner[0][0][0]}")
    
    return PairingList
    
def UpdatePoints(TeamPoints):
    #Updates Points for each Team
    #might have to create way to difference autowinner and winner from games since autowinner list is used differently

    #Updates Autowinner Score
    if len(TeamPoints) == 0 :
        print("No Autowinner") 
        
    else:
        print("Autowinner Points have been updated")
        print(TeamPoints[0][1])
        TeamPoints[0][1] = 1
    return TeamPoints
        


#------------------Main---------------
CreateTeams()
PairingList = FirstPairing(TeamList)
#print(f"This is pairing list {PairingList}")

PresentTeams()



