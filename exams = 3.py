#Phase 1 (Intialization)
day_of_the_week_n = ["Saturday", "Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
revert = False

print("=== Day-of-the-Week Calculator ===")
print("This program computes the day of the week for a particular calendar date.")
print()

#Phase 2 (Inputs)
q = int(input("What day of the month is it (1-31)?"))
print("\n\t> You selected q =", q)

m = int(input("What month is it (1-12)?"))
if m == 1 or m == 2:
    print("\n\t> You selected m =", (m+12))
else:
    print("\n\t> You selected m =", m)

year = int(input("What year is it?\n"))
k = year % 100
j = year // 100

if m == 2:
    print("\t> You have selected K =", k-1, "and J =", j)

elif m == 1:
    print("\t> You have selected K =", k+99, "and J =", j-1)

elif m == 7:
    print("\t> You have selected K =", k, "and J =", j)

else:
     print("\t> You have selected K =", k-1, "and J =", j)

#Phase 3 (Zeller's Formula)
#----Adjustment for Febuary and January 
if m == 1 or m == 2:
    m += 12
    j -= 1
    revert = True
    
h = (q + (13 * (m + 1)) // 5 + k + (k // 4) + (j//4) - (2 * j) % 7)

d = (((h + 5) % 7) + 1)


#Phase 4 (Output)   
#Revert for output
if revert == True:
    m -= 12
    j += 1

if m == 2:
    print("\nThe day on ", m, "/", q, "/", year, " is ", day_of_the_week_n[d-1], ".", sep="")

elif m == 1:
    print("\nThe day on ", m, "/", q, "/", year, " is ", day_of_the_week_n[d-2], ".", sep="")

else:
    print("\nThe day on ", m, "/", q, "/", year, " is ", day_of_the_week_n[d+1], ".", sep="")

