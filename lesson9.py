# def-funksiyalar
#def - функциялар


#

# def example():
#     return 'hello world'

# #return - qaytariw


# print(example())

# print(len('hello','asdasdasd'))


# def qosindi(a,b):#parameter
#     return a+b

# print(qosindi(123,600))

# def jup_sanlar2(my_list):
#     new_list =  []
#     for i in my_list:
#         if i%2==0:
#             new_list.append(i)
#     return new_list




# print(jup_sanlar([1,2,5,7,5,23,21,76,78]))

# print(range(1,20,2))
# print(range(1,20))
# print(range(20))
# print(range())


# def qosindi(a,b=100,c=0):#значения по умолчению
#     return a+b+c

# print(qosindi(1,2))
# print(qosindi(10))
# print(qosindi(1,2,3))

#args,kwargs


# print(1,2,3,123,5,7,7,5,4,32,2)
# print(123)

# def qaleegenshe(*args):
#     return args


# print(qaleegenshe(1,756,67,56,1231,43,2,45,7,5))


# def jup_sanlar(*args):
#     new_list = []
#     for i in args:
#         if i%2==0:
#             new_list.append(i)
#     return new_list
# def jup_sanlar2(my_list):
#     new_list =  []
#     for i in my_list:
#         if i%2==0:
#             new_list.append(i)
#     return new_list


# print(jup_sanlar(1,3,6,5,3,23,67,89,7,4,2,25,8,9,8,64,2,23,6,98,12323546356))

# print(jup_sanlar2([1,3,6,5,3,23,67,89,7,4,2,25,8,9,8,64,2,23,6,98]))


#kwargs - keywordarguments

# def magazin(**kwargs):
#     return kwargs


# print(magazin(dapter=1500,kitap=45000,ruchka=10000,plamaster=2000))



# def magazin(**kwargs):
#     result = {}
#     for key,value in kwargs.items():
#         if value<500:
#             result[key]=value

#     return result


# print(magazin(kurtka=1500,shalbar=450,etik=750,noski=50,qolqap=150,sharf=85,krossovka=650))




# MASALALAR
# 1
# def p(user):
#     n=user.strip(' ').lower()
#     s=n.count('a')
#     return n,s

# print(p(input('birzat yoooooz:')))


# 2
# def oila(ism,familiya):
#     n=ism.capitalize()
#     m=familiya.upper()
#     a=len(n)
#     b=len(m)
#     return n,m,a,b
# print(oila(input(),input()))



# 3
# def matn():
#     matn = input("Matn yaz: ")
#     print("Isalpha:", matn.isalpha())
#     print("Isdigit:", matn.isdigit())
#     print("Isalnum:", matn.isalnum())
#     print("Isupper:", matn.isupper())
# matn()


# 4
# def soz():
#     gap = input("Gap: ")
#     print("len:", len(gap))
#     print("Python soni:", gap.count("Python"))
#     print((gap.upper()).replace(' ','-'))
# soz()


# 5
# def login():
#     if (len(login) >= 5 and login.isalnum()):
#         print("Login qabul qilindi")
#     else:
#         print("QATEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEE")
# print(login(input('login yoz:')))


# 6
# def son():
#     j = []
#     t= []

#     for i in range(10):
#         son = int(input("San yaz: "))
#         if son % 2 == 0:
#             j.append(son)
#         else:
#             t.append(son)

#     print(j,('len j:',len(j)),('j yigindisi:',sum(j)))
#     print(t,('len t:',len(t)),('t yigindisi:',sum(t)))
# son()


# 7
# def soz():
#     words = ['python', 'javascript', 'html', 'programming', 'django']
#     u = words[0]
#     for i in words:
#         if len(i) > len(u):
#             u = i
#             return u
# print(soz)


# 8
