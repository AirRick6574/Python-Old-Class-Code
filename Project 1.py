day_of_the_week = ("Saturday" , "Sunday" , "Monday" , "Tuesday" , "Wednesday" , "Thursday" , "Friday")
reverse = False

print("=== Day-of-the-Week Calculator ===")
print("This program computes the day of the week for a particular calendar date.")
print()

d = int(input("What day of the month is it(1-31)"))
print("\n\t> You selected d =", d)

m = int(input("What month is it (1-12)?"))
if m ==1 or m == 2:
    print("\n\t> You selected m =", (m+12), "?")
else:
    print("\n\t> You selected m =", m)
    year = int(input("What year is it\n"))
s = year % 100
h = year // 100

if m ==2:
    print("\t> You have selected S =", s-1, "and H =", h)

elif m == 1:
        print("\t> You have selected S =", s+99, "and H =", h-1)
    
elif m == 7:
    print("\t> You have selected S =", s, "and H =", h)
else:
    
    if m== 1 or m == 2:
        m += 12
    h -= 1
    reverse = True 
    p = (s + (13* (m+1)) // 5 + k + (k//4) + (j/4) - (2*j) % 7)
    
    b = (((h+5)%7)+1)
    
if reverse == True:
    m-=12
    h+= 1 
if m == 2:
    print ("\n The day on ", m, "/" , s, "/", year, "is", day_of_the_week[p-1],",", sep="")

elif m == 1:
    print("\n The day on ", m, "/" , s, "/", year, "is", day_of_the_week[p-2],",", sep="")
else: 
    print("\n The day on ", m, "/" , s, "/", year, "is", day_of_the_week[p+1],",", sep="")