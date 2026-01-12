def funk1(matn):
    natija={}
    for i in matn:
        if i in natija:
            natija[i]+=1
        else:
            natija[i]=1   
   
    print(natija)

soz=input("soz kiriting:")
funk1(soz)