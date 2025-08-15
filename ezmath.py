def maxColunmSum(L):
    col_sum_list = []
    lsl = len(L[0])


    col_sum = 0 

    for idx in range(lsl):
        col_values = []
        for row in L:
            col_values.append(row[idx])
        print(idx, col_values)

        col_sum_list.append(col_sum)

    return max(col_sum_list)

x = maxColunmSum([[1,2,3,4], [4,5,6,100], [0,9,2,2]])


############
def maxColunmSum(L):
    col_sum_list = []
    lsl = len(L[0])


    for idx in range(lsl):
        col_values = []
        for jdx in len(L):
            col_values.append(L[jdx][jdx])
        print(idx, col_values)

    return max(col_sum_list)

x = maxColunmSum([[1,2,3,4], [4,5,6,100], [0,9,2,2]])


############
def maxColunmSum(L):
    col_sum_list = []
    lsl = len(L[0])


    for idx in range(lsl):
        col_values = []
        for sublist in L:
            col_values.append(sublist[idx])
        print(idx, col_values)

    return max(col_sum_list)

x = maxColunmSum([[1,2,3,4], [4,5,6,100], [0,9,2,2]])
