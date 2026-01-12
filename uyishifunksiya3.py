def funk1(list1:list , list2:list):
    yangi=[]
    uzunlik=max(len(list1),len(list2))
    for i in range(uzunlik):
        yangi.append(list1[i])
        yangi.append(list2[i])  

    if len(list1) > len(list2):
        for i in range(uzunlik, len(list1)):
            yangi.append(list1[i])
    else:
        for i in range(uzunlik, len(list2)):
            yangi.append(list2[i])
        
    print(yangi)
funk1( [1, 2, 3] , [11, 22, 33]) 