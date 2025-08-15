import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import random
from random import randrange


def plotSim(highIncomeRecord, lowIncomeRecord):
    """Helper function for sim_community() to generate a scatterplot displaying
    the wealth of each person in the simulation over 8 decades. High income
    values are plotted in red. Low income values are plotted in blue.

    Parameters:
        highIncomeRecord (list): all high income wealth lists from each year.
        lowIncomeRecord (list): all low income wealth lists from each year.
    """
    x = np.arange(len(highIncomeRecord))

    # plot wealth records
    plotWealthRecord(x, highIncomeRecord, '#882255', '.')
    plotWealthRecord(x, lowIncomeRecord, '#44AA99', '*')

    # plot labels/legend
    plt.xlabel("Year")
    plt.ylabel("Wealth Value")
    magenta_patch = mpatches.Patch(color='#882255', label='High Income')
    teal_patch = mpatches.Patch(color='#44AA99', label='Low Income')
    plt.legend(handles=[magenta_patch, teal_patch])
    plt.savefig('community.png')


def plotWealthRecord(x, record, markerColor, markerShape):
    """Helper function for plotSim(). Plots each individual wealth group.

    Parameters:
        x (list): List of x-axis values.
        record (list): The income record to be plotted.
        markerColor (str): String defining the color of markers.
        markerShape (str): String defining marker shape.
    """
    for i in range(len(record[0])):
        plotData = []
        for j in range(len(record)):
            plotData += [record[j][i]]
        plt.scatter(x, plotData, color=markerColor, marker=markerShape)


def plotWinsAcrossManyPlays(winnings):
    """ Takes the winnings from sim_many_plays() and graphs them
    to visualize the trend.

    Parameters:
        winnings (list): A list of winnings from sim_many_plays()
    """
    plt.xlabel("Number of Lottery Plays")
    plt.ylabel("Winnings")
    plt.plot(winnings)
    plt.savefig('winnings.png')


'''
 *****************************************************************************
 **
 ** Implement the functions below - Checkpoint A
 **
 *****************************************************************************
'''

def generate_lottery_numbers():
    """ Generates a list of 5 random integers between 1 and 42, inclusive, 
    with no duplicates. 

    Returns:
        list: A list of lottery numbers
    """

    return random.sample(range(1, 43), 5)
    pass


def count_matches(my_list, lottery_list):
    """ Takes two lists of equal length representing the player's chosen number 
    list and the generated lottery list and returns the number of matches between 
    my_list and lottery_list.

    For example, count_matches([10, 6, 20, 5, 7], [30, 6, 7, 40, 5]) will 
    return 3, since both lists contain 5, 6, 7.

    Parameters:
        my_list (list): Your lottery numbers.
        lottery_list (list): A list of the winning numbers.

    Returns:
        int: The number of matching integers
    """
    print(my_list, set(my_list))
   
    print(lottery_list, set(lottery_list))

    print(len(set(my_list) & set(lottery_list)))

    return len(set(my_list) & set(lottery_list))
    pass



def play_lottery_once():
    """ Uses generate_lottery_numbers() and count_matches() to return the
    reward gained in playing the lottery one time. The lottery costs $1 to enter.
    The game award is determined according to the Table derived from data published
    by the state of Georgia. (If a player wins "one free play", we simply
    calculate this as winning $1).

    Returns:
        int: The total dollar amount gained by playing the game
    """
    lott_match = count_matches(generate_lottery_numbers(), generate_lottery_numbers())
    
    if lott_match == 1 or lott_match == 0:
        return -1

    elif lott_match == 2:
        return 0

    elif lott_match == 3:
        return 10

    elif lott_match == 4:
        return 198

    elif lott_match == 5:
        return 212535
    
    pass


def sim_many_plays(n):
    """ Simulates a single person playing the lottery n times, to determine
    their overall winnings at the end of each simulated lottery.

    Parameters:
        n (int): The number of times the person plays the lottery.

    Returns:
        list: The total winnings after each of the n lotterys
    """
    awards = []
    for l in range(0,n):
        if l == 0:
            awards.append(play_lottery_once())
        else:
            awards.append(play_lottery_once() + awards[l-1])

    return awards

    pass


'''
 *****************************************************************************
 **
 ** Implement the functions below - Checkpoint B
 **
 *****************************************************************************
'''

def sim_lottery(incomeList, numPlays):
    """Uses play_lottery_once() to simulate the lottery for some list of
    indivudals from an income group. Within that group, the total 
    number of lottery plays are numPlays (of course, some individuals 
    might play multiple times). For each lottery ticket, the simulation
    picks a random individual from the incomeList and adds the game
    reward to that individual's wealth.

    Parameters:
        incomeList (list): wealth values for the given income group
        numPlayers (int): the number of players who will play the lottery

    Returns: None
    """
    for i in range(numPlays):
        
        lott_money = play_lottery_once()

        incomeList[random.randint(0, len(incomeList)-1)] += lott_money
        pass


def award_scholarship(incomeList, awardTotal):
    """Redistributes funds from the lottery in the form of a scholarship.
    Select a random recipient from the  income group list. Each recipient
    receives $1 added to their indivual wealth.

    Parameters:
        incomeList (list): indivual wealth values for the income group
        awardTotal (int): total amount of lottery funds to be rewarded
                          to members of this income group
    Returns: None
    """
    for i in range(awardTotal):

        incomeList[random.randint(0, len(incomeList)-1)] += 1
        pass


def generate_disparity_msg(highIncomeList, lowIncomeList, decade):
    """Generates a string that describes the percentages of wealth possessed
    by the higher income half and lower income half for any given year.

    Parameters:
        highIncomeList (list): list of weath of individuals
        lowIncomeList (list): list of weath of individuals
        decade (int): a number indicating the decade

    Returns:
        str: The string with a message about the wealth disparity

    """

    total_income = sum(highIncomeList) + sum(lowIncomeList)
    highIncomePercent = (sum(highIncomeList)/total_income) * 100
    lowIncomePercent = (sum(lowIncomeList)/total_income) * 100

    msg = f"Decade {decade}: High income group " +\
      f"has {highIncomePercent:.0f}% of the community's wealth. "+\
      f"Low income group has {lowIncomePercent:.0f}% "+\
      f"of the community's wealth."
    
    return msg
    
    pass




if __name__ == "__main__":

    seed = int(input('Enter a seed for the simulation: '))
    random.seed(seed)

    # Simulate 1000 plays by one person and plot the winnings.
    winnings = sim_many_plays(1000)
    plotWinsAcrossManyPlays(winnings)

    # data about each population's wealth
    low_income_group = [50,50,50,50,50]
    high_income_group = [100,100,100,100,100]

    # each group plays the lottery, some amount of times
    sim_lottery(low_income_group, 3)
    sim_lottery(high_income_group, 1)
    
    # each group is awarded scholarships, in some amount
    award_scholarship(high_income_group, 5)
    award_scholarship(low_income_group, 2)

    m = generate_disparity_msg(high_income_group, low_income_group, 1)
    print(m)






#-------------------------------

'''
 *****************************************************************************
 **
 ** Implement the functions below - Checkpoint C
 **
 *****************************************************************************
'''

def sim_community(years, communitySize):
    """Simulates the movement of money between high income and low income
    communities via the Georgia lottery and scholarship system over several
    years. The simulation is broken down into 7 steps, each described in the
    assignment:

        Step 1. Populate Wealth Lists
        Step 2. Initialize Record Lists
        Step 3. Play the Lottery
        Step 4. Award Scholarships
        Step 5. Update Record Lists
        Step 6. Display Wealth Distribution
        Step 7. Visualize the Simulation

    Parameters:
        years (int): number of years the simulation should be run
        communitySize (int): number of people in the community.

    Returns: None
    """

    # ---- STEP 1: Populate Wealth Lists
    # Fill highIncomeList and lowIncomeList with starting wealth values.

    highIncomeList = []
    lowIncomeList = []

    # ---- STEP 2: Initialize Record Lists
    # Initialize highIncomeRecord and lowIncomeRecord with a copy of the
    # starting ("year 0") values of highIncomeList and lowIncomeList.

    highIncomeRecord = []
    lowIncomeRecord = []

    # simulation loop
    for i in range(years):

        # ---- STEP 3: Play the Lottery
        # Use the sim_lottery() function to simulate community
        # wealth interactions.

        # ---- STEP 4: Award Scholarships
        # Use the award_scholarship() function to redistribute lottery funds
        # as scholarships.

        # ---- STEP 5: Update Record Lists
        # Update the income records every year.

        if i % 10 == 0:
            # ---- TASK 6: Display Wealth Distribution
            # Use generate_disparity_msg() to display the
            # wealth distribution every decade.
            pass

    # ---- STEP 7: Visualize the Simulation
    # Uncomment the next line to plot the simulation.
    # plotSim(highIncomeRecord, lowIncomeRecord)



if __name__ == "__main__":

    seed = int(input('Enter a seed for the simulation: '))
    random.seed(seed)
    print()

    # Simulate 1000 plays by one person and plot the winnings.
    winnings = sim_many_plays(1000)
    plotWinsAcrossManyPlays(winnings)

    # Simulate a community playing Lottery 5 with 30 people for 80 years.
    sim_community(80, 30)
