
def SumColMax(nest_l):
    NMax=[]
    LocalMax=[]
    for i in range(len(nest_l[0])):
        for i_row in range(len(nest_l)):
            LocalMax.append(nest_l[i_row][i])

        NMax.append(max(LocalMax))
        LocalMax.clear()

    return sum(NMax)

L = [ [5,7,10],
[3,2,1],
[6,9,4],
[8,5,2]]

print(SumColMax(L))
