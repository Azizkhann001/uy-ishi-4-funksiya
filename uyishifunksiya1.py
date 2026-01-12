def funk1(list1:list):
    
  nol_soni=list1.count(0)

  while 0 in list1:
      list1.remove(0)

  for i in range(nol_soni):
     list1.append(0)

  print(list1)
    
   
funk1([3,4,0,0,0,6,2,0,6,7,6,0,0,0,9,10,7,4,4,5,3,0,0,2,9,7,1])