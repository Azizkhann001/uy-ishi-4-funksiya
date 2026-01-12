def funk1(list1:list):
    new=[]
    for i in list1:
        if list1.count(i)>1:
            new.append(i)
    print(new)
a=list(map(int,input("Sonlar kiriting:").split()))
funk1(a)