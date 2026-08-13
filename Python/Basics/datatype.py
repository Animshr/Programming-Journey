# number=[1,2,3,4,5]
# number.insert(0,number.pop(3))
# print(number)

# num=1,2,3,4,5
# list=list(num)
# list.pop(4)
# list.insert(3,'4')
# print(list)

#difference symmetric_difference isdisjoint issubset
# a={1,2,3,4}
# b={4,5,6}
# c=b-a   #diff
# print(c)

# a={1,2,3,4}
# b={4,5,6}
# print(b.isdisjoint(a)) 

# a={1,2,3}
# b={1,2,3}
# print(a.issubset(b))

# a={1,2,3,4}
# b={4,5,6}
# print(a.symmetric_difference(b))


# items=[[1,2],[3,4,5],[5,7,8]]
# for i in items:
#     for j in i:
#         if j==3:
#             continue  #break
#         print(j)

items=[4,5,6,7]
for i in items:
    if i==5 or i==7:
        for j in range(1,11):
            print(i,'x',j,'=',i*j)

count=0
for x in[5,10,15]:
    count=count+1
print(count)