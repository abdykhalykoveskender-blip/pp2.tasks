fruits = ["ananas", "banana", "watermelon"]
for x in fruits:
    print(x, end=" ")
print("#######################################################")





a=20
for i in range(a):
    if i==15:
        break
    print(i)
print("#######################################################")
    






ages=[13, 24 , 100 ,18 , 45]
for i in ages:
    if i<18:
        print("Вы не совершеннолетний")
        continue
    else:
        print(i)
print("#######################################################")













numbers=[2,3,4,5,6,7,8]
for i in numbers:
    if i%2==0:
        i**=2
    elif i%2==1:
        continue
    print(i,end=" " )
print("\n#######################################################")













a=50
for i in range(a):
    if i==15:
        print("Очень много")
        break
    print(i, end=" ")
print("\n#######################################################")







a=["abs", 125, 2.230, True, "Eskendir"]
for i in a:
    print(type(i))