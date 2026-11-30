# 1
# n=[]
# h=[]
# for i in range(10):
#     a=input()
#     n.append(a)
# for i in n:
#     if len(i)>=5 and str(i).endswith('a'):
#             h.append(i)
# n.sort()
# print(n)
# print(h)


# 2
# dokon={
#     'Sut':15000,
#     'Qaymoq':10000,
#     'Qatiq':20000,
#     'Pishloq':25000,
#     'Pechonniy':30000,
#     'Makaron':15000
# }
# a=input()
# if a in dokon:
#     print(dokon[a])
# else:
#     print('Bunday mahsulot yoq')
# if dokon[a]>=100000:
#     print(a)

# for i,j in dokon.items():
#     chegirma= int(j-(j/100)*5)
# print(chegirma)



# 3
# sonlar=[1,2,3,10,5,6,8,8,2,10]
# a=set(sonlar)
# b=list(a)
# j=[]
# t=[]
# for i in sonlar:
#     if i%2==0:
#         j.append(i)
#     else:
#         t.append(i)
# print(j)
# print(t)

# 4
# s={
#     'Ziyoda':[98,97,96],
#     'Dilnoza':[98,97,96],
#     'Nigina':[60,60,60],
#     'Asal':[50,45,44],
#     'qoblan':[12,10,1]
# }
# for j,i in s.items():
#     d=(i[0]+i[1]+i[2])//3
#     if d>=86:
#         print('Alo')        
#     elif 71<d>85:
#         print('Yaxshi')
#     elif d<=70:
#         print('Qoniqarli')


# 5
# gap=input('Gap yoz:').split()
# royxat=list(gap)
# noyob=[]
# for i in royxat:
#     i.capitalize()
#     i.strip()
#     if royxat.count(i)==1:
#             noyob.append(i)
# print(noyob)

# 6
# kutibxona={
#     'kitob':'Richard',
#     'kitob2':'Richard2',
#     'kitob3':'Richard3'
# }
# a=input()
# print(kutibxona[a])

# 7
# a = {'Ziyoda','Dilnoz','Asal','Nigina','Qiyas'}
# b = {'Qoblan','Qiyas','Elbek','Sultan','Dilnoz'}
# print(a.difference(b))
# print(b.difference(a))
# print(a.intersection(b))
