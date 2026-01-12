def funk1(list1:list):
    yangi=[]
    for i in list1:
        if i not in yangi:
            yangi.append(i)
    print(yangi)

    
   
funk1( [[10, 20], [40], [30, 56, 25], [10, 20], [33], [40]])