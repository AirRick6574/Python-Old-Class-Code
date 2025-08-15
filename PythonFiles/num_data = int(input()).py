#Some comments are slightly useless or dumb as I like writing dumb/funny/unnecesary comments while making the project (Sorry)
import sys #Was planning on using sys but dont think i ever did tbh

#--------------------Phase 1 (Intialization)----------------

day_of_the_week_n = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]
revert = False #Reverter set to false so the program can preapre the revertion when needed later to convert the january and february numbers as needed, (This comment kinda came out confusing.....)
year_range_min = 1500000 #I choose a random number that is absurly high so that way it would never rule true intially in lines 68-72, I feel like there is a better way to this but i couldnt think of one....
year_range_max = 0 
weekdays_num = 0
weekends_num = 0

#---------------------Phase 1.5 (Inputs)-----------------------
print("=== Day-of-the-Week Calculator ===")
print("This program computes the day of the week for a particular calendar date.")
print()

date_count = int(input("How many dates do you want to compute?"))
if date_count <= 0: #Cancels program if number is not valid
    print()
    print(f"Error: {date_count} is not a valid input")
    sys.exit()

print()

if date_count <= 0:
    
    print()
    print(f"Error: {date_count} is not a valid input")
    sys.exit()

print()

#--------------Phase 1.5.5 Intializing For Loop for days--------

for day_count in range(0,date_count):

        
    #---------------Phase 2 (Inputs)------------
    #q should have a better variable name, but think of it as the variable assigned for day, will repeat this to make readibility easy to remember
    q = int(input("What day of the month is it (1-31)?"))

    print()
    
    #M for month
    m = int(input("What month is it (1-12)?"))

    print()

    year = int(input("What year is it?\n"))
        
    #-----------Phase 3 (Zeller's Formula)----------------

    #Adjustment for Febuary and January 
    if m == 1 or m == 2:
        m += 12
        year -= 1
        revert = True

    #K shoudl also have a btter name, i kept it like this as it was easier for me when applying the formula provided, same with J
    #K is the last two digits
    #J is the first two, will repeat these as well

    k = year % 100
    j = year // 100

    #This Creates the numbers to be used in the summary and also determines if they needed to be adjusted based on if they were in february or january 
    if year < year_range_min:
        if m == 14 or m == 13:
            year_range_min = year+1
        else: 
            year_range_min = year 

    if year > year_range_max:
        if m == 14 or m == 13:
            year_range_max = year+1
        else: 
            year_range_max = year  

    #---------------Phase 3.5, Calculations------------

    #q should have a better variable name, but think of it as the variable assigned for day, will repeat this to make readibility easy to remember
    #K is the last two digits
    #J is the first two, will repeat these as well
        
    h = (q + ((13 * (m + 1)) // 5) + k + (k // 4) + (j//4) - (2 * j) % 7)

    d = (((h + 5) % 7) + 1)

    d = (d) % 7 #Formula gathered to make adjusting the mm/dd/year and day of the week easier as i was intially having problems, custom made (Flex emoji) (This took me a whie but i felt so smart doing it, I also feel as if I missed something that would not needed me to use it or forgot to read something. Looking back once again again, this looks so simple and now i feel dumb. )
    #Does this by gathering the modulus of d to apply to the day of the week system as the intial formula for d did not work out. 

    #-------------Phase 4 (Output)-----------
       
    #Revert for output
    if revert == True:
        if m > 12:
            m-= 12
            year += 1

    #prints by mm/dd(q)/year then what day of the week it is

    print("\nThe day on ", m, "/", q, "/", year, " is ", day_of_the_week_n[d], ".", sep="")
    print()

    #Check for Weekend(Code checks to see if it is the weekend to add to the counter)
    if day_of_the_week_n[d] == "Saturday" or day_of_the_week_n[d] == "Sunday":
        weekends_num += 1

    else:
        weekdays_num += 1
    
    #This just prevents the last print from ever being printed at the end of the loop, (This was lowkey causing me major pain despite how little of a problem it was)
    if day_count != date_count-1:
        print()

#---------------Phase 5 (Summary)------------
        
print("Summary Report")
print(f'\tRange of years provided are from {year_range_min} - {year_range_max}')
print(f'\tTotal number of weekdays are {weekdays_num}')
print(f'\tTotal number of weekends are {weekends_num}')