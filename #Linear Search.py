#Linear Search 
"""
How do we tell if 97 is on the list 
A = [17, 3, 100, 19, 25, 255, -3]

Function with 2 parameters: List and a element 

Return either the element's kist in the list , or -1 if the element does not appear in the list 

"""

"""
2 ways of doing this:

for i in range(len(L)):
    if 97 == L[i]:
        print("I found it")

2th way 
if 97 in L: 
    print("I found it")

"""

def linearSearch(L, elm):
    for idx in range(len(L)):
        if L[idx] == elm:
            return idx
        
    return -1


"""
Search thru main strategy (start in middle, go greather than or less than, continue from there)

(end + start)//2  = acutal middle position between the 2
(end - start)//2 = position to get to the middle

If we are looking at an element betwwen the start and th end, the middle is smaller than our target (less than), we should look between the position 
(end + start)//2 + 1, end

"""

def BinarySearch(L, target):
    start = 0 
    end = len(L)-1
    

    #Runs inf until a return is created which breaks function
    while True:
        #Gets actual position of middle and assigns middle
        MiddleElementIndex = (start + end)//2
        middle = L[MiddleElementIndex]

        #Start becomes middle index + 1 (prevents consideration of middle index)
        if target > middle:
            start = MiddleElementIndex + 1

        #end becomes middle index - 1 (prevents consideration of middle index)
        if target < middle:
            end = MiddleElementIndex

        #IF found or number is equal to (returns position of number)
        else:
            return MiddleElementIndex


#A sort is required to check that the list is in alphabetical order
#The code doesnt actually check if the list has the function, it just plays with alphabetical letters (if target is lower than or greater than middle )and only calls list to check when it calls a neew variable for middle

def BinarySearch(L, target):
    start = 0 
    end = len(L)-1
    

    #prevents a endless loop when start and end are swapped (gives up :/ )
    while end >= start:
        #Gets actual position of middle and assigns middle
        MiddleElementIndex = (start + end)//2
        middle = L[MiddleElementIndex]

        #Start becomes middle index + 1 (prevents consideration of middle index)
        if target > middle:
            start = MiddleElementIndex + 1

        #end becomes middle index - 1 (prevents consideration of middle index)
        if target < middle:
            end = MiddleElementIndex

        #IF found or number is equal to (returns position of number)
        else:
            return MiddleElementIndex
        
    return -1

list = ["Blaster", "Crown", "Goggles", "EvilGnome", "Pipe", "Trojan",]

sorted_list = sorted(list)

target_g = "Crown"

BS = BinarySearch(sorted_list, target_g)