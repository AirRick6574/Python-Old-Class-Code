"""
9.21 City Search (Part A, Reading a file)
In this part, we are going to read data from a file and print its contents. In later parts, we will search through this data.

A code template and some text files to test your code is already provided to you. Take a moment to look over them and download the text files.

Investigate print_list
The function print_list, is given to you. This function prints the contents of a list. It uses the enumerate function that you may not have seen before: experiment with it in PythonTutor using this starter code. Ask for help with any questions.

Implement readfile
Write the function readfile according the specification in its docstring. For example: using the file cities-small.txt, the function readfile('cities-small.txt') returns the list

['Santa Rosa\n', 'Petaluma\n', 'Rohnert Park\n', 'Windsor\n', 'Healdsburg\n']
Note: Notice the trailing newline characters '\n' after each element in the list. We will remove them in the main function later. You do not need to do anything to strip these out yet.

Complete main
For the main logic, replace pass with logic implementing the following:

Prompt the user for the name of a file to read.

Call the readfile function to retrieve the contents of that file, saving its return value (a list) in some variable (lets call it YourList).

Remove the trailing newline characters from elements of your list by adapting the code below

YourList = [line.rstrip() for line in YourList]
Where rstrip strips whitespace characters from the end of each line.
This code employs a "list comprehension" pattern, discussed elsewhere in our book textbook.
Prints the number of lines in the file

Calls the print_list function to print the list (after you removed the trailing newline characters)

Sample output when the file provided is cities-small.txt

Number of lines in file: 5
0: Santa Rosa
1: Petaluma
2: Rohnert Park
3: Windsor
4: Healdsburg
"""

"""
Part B
9.22 City Search (Part B, Linear Search)
In this part, we will search through the data, implementing linear search. In the next part, we will employ binary search.

Implement linear_search
Add the following function definition to your program:

def linear_search(search_list, value_to_find):
    '''Uses linear search to find the position of an item in a list.

    Parameters:
        search_list (list): The list.
        value_to_find (str): The item to search for.

    Returns:
        int: The position of the item in the list, or None if not found.
    '''
    pass
Write code in linear_search to do the following:

Loop over the items in your list
Compare each item, in turn, to value_to_find
If an item matches the value you are trying to find, return its position in the list immediately. You do not need to explicitly return None, but you should make sure that your code does not return anything if the item is not in the list.
Complete main
In main, add code to do the following:

Prompt the user to enter name of a city.
Call your linear search function to get the position of the city entered by the user.
Print the result.
Sample Input/Output
Sample output when the file provided is cities-small.txt and the city provided is Rohnert Park

Number of lines in file: 5
0: Santa Rosa
1: Petaluma
2: Rohnert Park
3: Windsor
4: Healdsburg

(Linear Search) The position of Rohnert Park is 2
Sample output when the file provided is cities-small.txt and the city provided is Cotati

Number of lines in file: 5
0: Santa Rosa
1: Petaluma
2: Rohnert Park
3: Windsor
4: Healdsburg

(Linear Search) The position of Cotati is None
"""

"""
Part C
.23 City Search (Part C, Binary Search)
In this part, we will extend our code to also implement binary search.

Prepare the list
Binary search only works if the input list is sorted. Currently, our lists are not sorted. After printing the list of cities, use the sort() method to sort the list and then print the sorted list.

When the file is cities-small.txt and the city is Rohnert Park, your enhanced program should have the below output:

Number of lines in file: 5
The original list of cities is:
0: Santa Rosa
1: Petaluma
2: Rohnert Park
3: Windsor
4: Healdsburg

After sorting, the new list is:
0: Healdsburg
1: Petaluma
2: Rohnert Park
3: Santa Rosa
4: Windsor

(Linear Search) The position of Rohnert Park is 2
Implement binary_search
Add the following function definition to your program:

def binary_search(search_list, value_to_find):
    '''Uses a binary search function to find the position of an item in a list.

    Args:
        search_list (list): The list.
        value_to_find (str): The item to search for.

    Returns:
        int: The position of the item in the list, or None if it is not in the list.
    '''
    pass
You may use the code provided in the "Binary Search" section of this chapter to implement your function. Make sure you understand all the variables involved. Also, note that the above function returns None if the value_to_find is not found in the search_list.

Inside the definition of binary_search add code to your while loop to count the number of loop iterations. Print the value of this counter just before you return from the function. (Because your function can return from two different places, you will need to insert two print statements.)

Complete main
In main, after calling your linear search function, add code to do the following:

Call your binary search function to get the position of the city entered by the user.
Print the result.
Sample Input/Output
Sample output when the file provided is cities-small.txt and the city provided is Rohnert Park

Number of lines in file: 5
The original list of cities is:
0: Santa Rosa
1: Petaluma
2: Rohnert Park
3: Windsor
4: Healdsburg

After sorting, the new list is:
0: Healdsburg
1: Petaluma
2: Rohnert Park
3: Santa Rosa
4: Windsor

(Linear Search) The position of Rohnert Park is 2
**Binary search iterations: 1
(Binary Search) The position of Rohnert Park is 2
Sample output when the file provided is cities-small.txt and the city provided is SSU

Number of lines in file: 5
The original list of cities is:
0: Santa Rosa
1: Petaluma
2: Rohnert Park
3: Windsor
4: Healdsburg

After sorting, the new list is:
0: Healdsburg
1: Petaluma
2: Rohnert Park
3: Santa Rosa
4: Windsor

(Linear Search) The position of SSU is None
**Binary search iterations: 2
(Binary Search) The position of SSU is None
"""

"""

Program: CS 115 Lab 08

Author: Your name
Description: This program will open a file and then search its contents
    using linear and binary search.
"""

"""
BINARY CODE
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
"""




def binary_search(search_list, value_to_find):
    '''Uses a binary search function to find the position of an item in a list.

    Args:
        search_list (list): The list.
        value_to_find (str): The item to search for.

    Returns:
        int: The position of the item in the list, or None if it is not in the list.
    '''
    start = 0 
    end = len(search_list)-1
    bin_counter = 0 

    #Prevents endless loop 
    while end >= start:

        #Gets middle POS 
        MiddleElmIndex = (start + end)//2
        middle = search_list[MiddleElmIndex]

        #Start becomes middle index + 1 (prevents consideration of middle index)
        if value_to_find > middle:
            bin_counter += 1 
            start = MiddleElmIndex + 1

        #end becomes middle index - 1 (prevents consideration of middle index)
        elif value_to_find < middle:
            bin_counter += 1 
            end = MiddleElmIndex-1

        #IF found or number is equal to (returns position of number)
        else:
            bin_counter += 1 
            print(f"**Binary search iterations: {bin_counter}\n(Binary Search) The position of {value_to_find} is {MiddleElmIndex}")
            return MiddleElmIndex
        
    #Returns none if elm cannont be found
    print(f"**Binary search iterations: {bin_counter}\n(Binary Search) The position of {value_to_find} is None")
    return "None"
        

def linear_search(search_list, value_to_find):
    '''Uses linear search to find the position of an item in a list.

    Parameters:
        search_list (list): The list.
        value_to_find (str): The item to search for.

    Returns:
        int: The position of the item in the list, or None if not found.
    '''

    for i in range(len(search_list)):
        if search_list[i] == value_to_find:
            print(f"\n(Linear Search) The position of {value_to_find} is {i}")
            return i
            
        if i+1 == len(search_list):
            print(f"\n(Linear Search) The position of {value_to_find} is None")
    pass

def readfile(filename):
    '''Reads the entire contents of a file into a list using the readlines() method.

    Args:
        filename (str): The name of the file to read.


    Returns:
        list: Each element of this list is a line from the text in the file.
    '''
    r_file = open(filename, "r")
    file_list = r_file.readlines()
    return file_list

    
def print_list(list_to_print):
    '''Prints the contents of a list.

    Args:
        list_to_print (list): The list to print.
    '''
    for i, item in enumerate(list_to_print):
        print(i, ': ', item, sep="")

def sorted_print_list(list_to_print):
    '''Prints the contents of a list.

    Args:
        list_to_print (list): The list to print.
    '''
    sorted_list = sorted(list_to_print)
    for i, item in enumerate(sorted_list):
        print(i, ': ', item, sep="")

    return sorted_list
        

if __name__ == '__main__':
    '''Reads and prints a file's contents.
    '''
    prompt = input()
    

    yourList = readfile(prompt)
    counter = len(yourList)

    #First Output OG list
    yourList = [line.rstrip() for line in yourList]
    print(f"Number of lines in file: {counter}")
    print(f"The original list of cities is:")
    print_list(yourList)

    #Second Output Sorted list
    city_prompt = input()
    print(f"\nAfter sorting, the new list is:")
    gb_sorted_list = sorted_print_list(yourList)

    #Begans Third output, Linear Search
    pos = linear_search(gb_sorted_list, city_prompt)

    #Begans forth output, Sorted Binary Search 
    pos_bin = binary_search(gb_sorted_list, city_prompt)


   

    pass


    