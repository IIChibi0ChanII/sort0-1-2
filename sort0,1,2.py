def sort_(arr):
    zero = 0
    one = 0
    two = 0
    new_lst = []
    for i in range(len(arr)):
        if arr[i] == 0:
            zero+=1
        elif arr[i] == 1:
            one+=1
        elif arr[i] == 2:
            two+=1
    for i in range(zero):
        new_lst.append(0)
    for i in range(one):
        new_lst.append(1)
    for i in range(two):
        new_lst.append(2)

    return new_lst

print(sort_([1,1,2,0,2,1,0,1,0,0,0,2]))