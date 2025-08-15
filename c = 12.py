def getColMax(nest_L, int_j):
    Max_N = []
    for i in range(len(nest_L)):
        Max_N.append(nest_L[i][int_j])

    return max(Max_N)


L = [ [5,7,10],
      [3,2,1],
      [6,9,4],
      [8,5,2]]

print(getColMax(L,1))   
