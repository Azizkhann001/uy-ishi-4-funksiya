def funk1(list1:list, list2:list):
    new=[]
    for i in list1:
        if i in list2 and i not in new:
            new.append(i)

    print(new)
    
   
funk1( [1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89] , [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13])