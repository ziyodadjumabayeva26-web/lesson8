#class


#methods,funkciyalar,operatorlar

#.lower(),.upper(), .append() , .capitalize(), .isalnum(), .startwiht()
#len() , range(), list(), set(), int(),sum(),input()
#if,elif,else,for,in,while, def 


#type()

# print(type('123123'))
# print(type(123))
# print(type([1,2,4,5]))
# print(type((1,2,34,56)))



# class Misali:
#     a = 55

#     def qosiw(self,san):
#         self.a = self.a + san
#         return self.a
#     def append(self,san):
#         self.a = self.a * san
#         return self.a



# my_l = list()
# print(my_l)

# b = Misali()
# print(b.a)

# c = Misali()
# # print(c.qosiw(25))
# c.append(2)
# print(c.a)
# my_l = list()
# my_l.append(123)

#update,remove()


#

# class Smartphone:
#     def __init__(self,color,camera,model,price=1000):
#         self.price = price
#         self.color = color
#         self.camera = camera
#         self.model = model
    
#     def skidka(self,money):
#         self.price = self.price - money

#     def show_info(self):
#         return f'''Cenasi-{self.price}
# Reni - {self.color},
# Camerasi - {self.camera},
# Modeli-{self.model}
# '''


# samsung = Smartphone(price=3000000,color='black',camera='64mp',model='A05 s')
# # print(samsung.price)
# samsung.skidka(200000)
# print(samsung.show_info())




# 1
# class avtomobil:
#     model='molibu'
#     rang='qora'

# a=avtomobil()
# print(a.model,a.rang)



# 2
# class kvatrat:
#     yuza=5
#     def yuz(self):
#         self.yuza=self.yuza**2
#         return self.yuza

# a=kvatrat()
# print(a.yuz())


# 3
# class kalkulyator:
#     son1=20
#     son2=4
#     def kobeytiruw(self):
#         self.son1=self.son1*self.son2
#         return self.son1
#     def boluw(self):
#         self.son1=self.son1//self.son2
#         return self.son1
# a=kalkulyator()
# print(a.boluw(),a.kobeytiruw())


# 4
# class kitob:
#     def __init__(self,nomi,muallifi,sahifalar_soni):
#         self.nomi=nomi 
#         self.muallifi=muallifi
#         self.sahifalar_soni=sahifalar_soni
#     def show_info(self):
#         return f'''Nomi:{self.nomi}
# Muallifi:{self.muallifi}
# Sahifalar soni:{self.sahifalar_soni}
# '''
# a=kitob(nomi="G'urur va andisha",muallifi='Jeyn Ostin',sahifalar_soni=375)
# print(a.show_info())



# # 5
# class doira:
#     def __init__(self,radius):
#         self.radius=radius
#     def uzunlik(self):
#         self.radius=2*(3.14)*self.radius
#         return self.radius
#     def yuza(self):
#         self.radius=(self.radius*2)*(self.radius**2)
#         return self.radius
# a=doira(radius=5)
# print(a.uzunlik(),a.yuza())