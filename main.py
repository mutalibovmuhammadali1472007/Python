# fruits = [
#     "apple", 
#     "banana", 
#     "orange", 
#     "peach", 
#     "cherry",
# ]

# for fruit in fruits:
#     if fruit[-1] == "e":
#         print(fruit)


# fruits = [
#     "apple", 
#     "banana", 
#     "orange", 
#     "peach", 
#     "cherry",
# ]
     
# longest = ""
# for fruit in fruits:
#     if len(fruit) > len(longest):
#         longest = fruit

# print(longest)

# n = [2, 1, 45, 35, 0, -9, 24, 0, 90,]
# print(n)

# for i in range(len(n)):
#     for j in range(len(n)):
#         if n[i] <= n[j]:
#             t = n[i]
#             n [1] = n [j]
#             n[j] = t
            
# print(n[-2])


# a = int(input("a: "))
# b = int(input("b: "))

# s = 0
# while s + b <= a:
#     s += b

# boshi = a - s
# print(boshi)



# a = int(input("a: "))
# b = int(input("b: "))

# soni = 0
# qoldiq = a

# while qoldiq >= b:
#     qoldiq -= b
#     soni += 1

# print(soni)




# n = int(input("n: "))
# k = int(input("k: "))

# butun = 0
# qoldiq = n

# while qoldiq >= k:
#     qoldiq -= k
#     butun += 1

# print("butun qismi:", butun)
# print("qoldiq:", qoldiq)



# n = int(input("n: "))

# p = 1
# while p < n:
#     p *= 3

# if p == n:
#     print("3 - ning darajasi")
# else:
#     print("3 - ning darajasi emas")



# n = int(input("n: "))

# p = 1
# k = 0

# while p < n:
#     p *= 2
#     k += 1

# if p == n:
#     print("k =", k)
# else:
#     print("n = 2 ning darajasi emas")


# n = int(input("n: "))

# result = 1
# i = n 

# while i > 0:
#     result *= i
#     i -= 2
#     print(result)
    


# n =int(input("n: "))
# k = 1 
# while k*k <= n:
#        k +=1
#        print(k)
       
       
       
# n= int(input("n: "))
# k = 1
# while (k+1) * (k+1) <= n:
#     k +=1
#     print(k)



# n = int(input("n: "))

# k = 0
# p = 1

# while p <=n:
#     p*=3
#     k+=1
#     print(k)



# n = int(input("n: "))
# k = 0
# p = 1
# while (p*3)<=n:
#     p*=3
#     k+=1
#     print(k)



# n = int(input("n: "))

# if n > 0:
#     n += 1
#     print(n)




# n = int(input("n: "))

# if n > 0:
#     n += 1
# else:
#     n -= 2
#     print(n)



# n=int(input("n: "))

# if n > 0:
#     n += 1
# elif n < 0:
#     n -= 2
# else:
#     n = 10
#     print(n)



# a = int(input("a: "))
# b = int(input("b: "))
# c = int(input("c: "))

# count = 0

# if a > 0:
#     count+=1
# if b > 0:
#     count+=1
# if c > 0:
#     count+=1
#     print("musbat sonlar soni:", count)




# a = int(input("a: "))
# b = int(input("b: "))
# c = int(input("c: "))

# musbat = 0
# manfiy = 0

# for x in (a, b, c):
#     if x > 0:
#         musbat += 1
#     elif x < 0:
#         manfiy += 1
#         print("musbat sonlar soni:", musbat)
#         print("manfiy sonlar soni:", manfiy)


# a = int(input("a: "))
# b = int(input("b: "))

# if a > b:
#     print("kattasi:", a)
# else:
#     print("kattasi:", b)




# a = int(input("a: "))
# b = int(input("b: "))

# if a < b:
#     print("kichigi:", a)
# else:
#     print("kichigi:", b)



# a = int(input("a: "))
# b = int(input("b: "))

# maxi = a
# mini = b

# if b > a:
#     maxi = b
#     mini = a
#     print("kattasi:", maxi)
#     print("kichigi:", mini)



# a = float(input("a: "))
# b = float(input("b: "))

# if a > b:
#     a,b = b,a
#     print("a:", a)
#     print("b:", b)


# a = int(input("a: "))
# b = int(input("b: "))

# if a!=b:
#     a=b=a+b
# else:
#     a=b =0
#     print("a:", a)
#     print("b:", b)



# a=int(input("a: "))
# b=int(input("b: "))

# if a!=b:
#     if a>b:
#         a=b=a
#     else:
#         a=b= b
# else:
#     a =b =0
#     print("a:", a)
#     print("b:", b)


# a = int(input("a: "))
# b = int(input("b: "))
# c = int(input("c: "))

# if a<=b and a<=c:
#     print("kichigi:", a)
# elif b<=a and b<=c:
#     print("kichigi:", b)
# else:
#     print("kichigi:", c)



# l = int(input())
# print(l // 100)


# m = int(input())
# print(m // 1000)


# size = int(input())
# print(size // 1024)


# a= int(input())
# b = int(input())
# count = 0
# temp = a
# while temp >=b:
#     temp -=b
#     count += 1
# print(count)



# a = int(input())
# b = int(input())
# temp = a
# while temp >= b:
#     temp -= b
# print(temp)




# n = int(input())
# print("onliklar xonasi:", n // 10)
# print("birliklar xonasi:", n % 10)




# n = int(input())
# sum_digits = (n // 10) + (n % 10)
# print(sum_digits)




# n = int(input())
# print("birliklar xonasi:", n % 10)
# print("onliklar xonasi:", (n // 10) % 10)



# n = int(input())
# rev = (n % 10) * 100 + ((n // 10) % 10) * 10 + (n // 100)
# print(rev)



# n = int(input())
# new_num = ((n % 100) * 10) + (n // 100)
# print(new_num)



# n = int(input())
# thousands = (n // 1000) % 10
# print(thousands)




# #7# B soni A va C orasida yotadi
# a = int(input('a: '))
# b = int(input('b: '))
# c = int(input('c: '))
# check = (a <= b <= c) or (c <= b <= a)
# print(check)

# #8# A va B sonlari toq sonlar
# a = int(input("a: "))
# b = int(input("b: "))
# check = (a % 2 ==1) and (b % 2 ==1)
# print(check)

# #9# A va B sonlarining hech bo‘lmaganda bittasi toq son
# a = int(input("a: "))
# b = int(input("b: "))
# check= (a % 2 ==1) or (b % 2 ==1)
# print(check)

# #10# A va B sonlarining faqat bittasi toq son
# a = int(input("a: "))
# b = int(input("b: "))
# check = (a % 2 ==1) != (b % 2 ==1)
# print(check)

# #11# A va B sonlarining har ikkisi ham toq yoki juft
# a = int(input("a: "))
# b = int(input("b: "))
# check = (a % 2 ==b % 2 )
# print(check)

# #12# A, B, C sonlarining hech bo‘lmaganda biri musbat
# a = int(input("a: "))
# b = int(input("b: "))
# c = int(input("c: "))
# check = (a>0) or (b>0) or (c>0)
# print(check)

# #15# A, B, C sonlardan faqat ikkitasi musbat son
# a = int(input("a: "))
# b = int(input("b: "))
# c = int(input("c: "))

# check = ((a > 0 and b > 0 and c <= 0) or
#          (a > 0 and b <= 0 and c > 0) or
#          (a <= 0 and b > 0 and c > 0))

# print(check)

# #17#Berilgan son uch xonali toq
# a = int(input("a: "))
# check = ( 100 <= a <= 999) and (a % 2 ==1)
# print(check)

# #18#Hech bo‘lmaganda 2 tasi bir-biriga teng
# a = int(input("a: "))
# b = int(input("b: "))
# c = int(input("c: "))
# check = (a==b) or (a==c) or (b==c)
# print(check)

# #19#Hech bo‘lmaganda bir jufti o‘zaro qarama-qarshi
# a = int(input("a: "))
# b = int(input("b: "))
# c = int(input("c: "))
# check = (a==-b) or (b==-c) or (b==-c)
# print(check)

# #20#Ushbu sonning barcha raqamlari har xil
# a = int(input("a = "))
# x = a // 100
# y = (a // 10) % 10
# z = a % 10
# check = (x != y) and (x != z) and (y != z)
# print(check)

# #21#Raqamlari ketma-ket o‘suvchi bo‘lib joylashgan”
# a = int(input("a = "))
# x = a // 100
# y = (a // 10) % 10
# z = a % 10
# check = (x < y) and (y < z)
# print(check)

# #22#Raqamlari ketma-ket o‘suvchi yoki kamayuvchi ketma-ketlikda
# a = int(input("a = "))
# x = a // 100
# y = (a // 10) % 10
# z = a % 10
# check = (x < y) and (y < z) or (x>y) and (y>z)
# print(check)

# #23#Sonni chapdan o‘qiganda ham, o‘ngdan o‘qiganda ham bir xil
# a = int(input("a = "))
# x = a // 100
# y = (a // 10) % 10
# z = a % 10
# check = (x == z)
# print(check)

# #24#Ax² + Bx + C = 0 kvadrat tenglama haqiqiy ildizga ega
# a = int(input("a = "))
# b = int(input("b = "))
# c = int(input("c = "))

# d = b ** 2 - 4* a ** c 
# check = (d >= 0)
# print(check)

# #25#Koordinatalari (x, y) bo‘lgan nuqta II chorakda joylashgan
# x = int(input("x: "))
# y = int(input("Y: "))
# check = (x<0) and (y>0)
# print(check)

# #26#Koordinatalari (x, y) bo‘lgan nuqta III chorakda joylashgan
# x = int(input("x: "))
# y = int(input("Y: "))
# check = (x<0) and (y<0)
# print(check)

# #28#Koordinatalari (x, y) bo‘lgan nuqta koordinata o‘qida joylashmagan
# x = int(input("x: "))
# y = int(input("Y: "))
# check = (x==0) or (y==0)
# print(check)

# #29#Nuqta (x, y) to‘g‘ri to‘rtburchakning ichida joylashgan bo‘lishi uchun,
# #uning x koordinatasi x1 va x2 orasida,
# #va y koordinatasi y1 va y2 orasida bo‘lishi kerak.
# x1 = int(input("x1 = "))
# y1 = int(input("y1 = "))
# x2 = int(input("x2 = "))
# y2 = int(input("y2 = "))
# x = int(input("x = "))
# y = int(input("y = "))

# natija = (x1 < x < x2) and (y1 < y < y2)
# print(natija)

# #30# a, b, c tomonli uchburchak teng tomonli bo‘ladi.
# a = int(input("a: "))
# b = int(input("b: "))
# c = int(input("c; "))
# check = (a==b==c)
# print(check)


# #31# a, b, c tomonli uchburchak teng yonli bo‘ladi.
# a = int(input("a: "))
# b = int(input("b: "))
# c = int(input("c; "))
# check = (a==b) or(b==c) or (a==c)
# print(check)

# #32# a, b, c tomonli uchburchak to‘g‘ri burchakli bo‘ladi
# a = int(input("a = "))
# b = int(input("b = "))
# c = int(input("c = "))
# print(a*a + b*b == c*c or a*a + c*c == b*b or b*b + c*c == a*a)

# #33# a, b, c tomonli uchburchak yasash mumkin
# a = int(input("a: "))
# b = int(input("b: "))
# c = int(input("c: "))
# print(a + b > c and a + c > b and b + c > a)

# #34# Berilgan (x, y) maydon oq bo‘lsa — rost
# x = int(input("x: "))
# y = int(input("Y: "))
# check = ((x + y) % 2 == 0)
# print(check)

# #35# Berilgan maydonlar bir xil rangda.
# x1 = int(input("x1 = "))
# y1 = int(input("y1 = "))
# x2 = int(input("x2 = "))
# y2 = int(input("y2 = "))
# print((x1 + y1) % 2 == (x2 + y2) % 2)

# #36# Ruh bir yurishda bir maydondan ikkinchisiga o‘ta oladi
# x1 = int(input("x1 = "))
# y1 = int(input("y1 = "))
# x2 = int(input("x2 = "))
# y2 = int(input("y2 = "))
# check = (x1==x2) or (y1==y2)
# print(check)


# #37# Shoh bir yurishda bir maydondan ikkinchisiga o‘ta oladi.
# x1 = int(input("x1 = "))
# y1 = int(input("y1 = "))
# x2 = int(input("x2 = "))
# y2 = int(input("y2 = "))
# check = (abs(x1 - x2) <= 1 and abs(y1 - y2) <= 1)
# print(check)


# #38# Fil bir yurishda bir maydondan ikkinchisiga o‘ta oladi
# x1 = int(input("x1 = "))
# y1 = int(input("y1 = "))
# x2 = int(input("x2 = "))
# y2 = int(input("y2 = "))
# check = (abs(x1 - x2) == abs(y1-y2))
# print(check)

# #39# Farzin bir yurishda bir maydondan ikkinchisiga o‘ta oladi
# x1 = int(input("x1 = "))
# y1 = int(input("y1 = "))
# x2 = int(input("x2 = "))
# y2 = int(input("y2 = "))
# check = (x1 == x2 or y1==y2 or abs(x1 - x2) == abs(y1-y2))
# print(check)


# #40# Ot bir yurishda bir maydondan ikkinchisiga o‘ta oladi.
# x1 = int(input("x1 = "))
# y1 = int(input("y1 = "))
# x2 = int(input("x2 = "))
# y2 = int(input("y2 = "))
# print((abs(x1 - x2) == 2 and abs(y1 - y2) == 1) or (abs(x1 - x2) == 1 and abs(y1 - y2) == 2))




# #7# B soni A va C orasida yotadi
# a = int(input('a: '))
# b = int(input('b: '))
# c = int(input('c: '))
# check = (a <= b <= c) or (c <= b <= a)
# print(check)

# #8# A va B sonlari toq sonlar
# a = int(input("a: "))
# b = int(input("b: "))
# check = (a % 2 ==1) and (b % 2 ==1)
# print(check)

# #9# A va B sonlarining hech bo‘lmaganda bittasi toq son
# a = int(input("a: "))
# b = int(input("b: "))
# check= (a % 2 ==1) or (b % 2 ==1)
# print(check)

# #10# A va B sonlarining faqat bittasi toq son
# a = int(input("a: "))
# b = int(input("b: "))
# check = (a % 2 ==1) != (b % 2 ==1)
# print(check)

# #11# A va B sonlarining har ikkisi ham toq yoki juft
# a = int(input("a: "))
# b = int(input("b: "))
# check = (a % 2 ==b % 2 )
# print(check)

# #12# A, B, C sonlarining hech bo‘lmaganda biri musbat
# a = int(input("a: "))
# b = int(input("b: "))
# c = int(input("c: "))
# check = (a>0) or (b>0) or (c>0)
# print(check)

# #15# A, B, C sonlardan faqat ikkitasi musbat son
# a = int(input("a: "))
# b = int(input("b: "))
# c = int(input("c: "))

# check = ((a > 0 and b > 0 and c <= 0) or
#          (a > 0 and b <= 0 and c > 0) or
#          (a <= 0 and b > 0 and c > 0))

# print(check)

# #17#Berilgan son uch xonali toq
# a = int(input("a: "))
# check = ( 100 <= a <= 999) and (a % 2 ==1)
# print(check)

# #18#Hech bo‘lmaganda 2 tasi bir-biriga teng
# a = int(input("a: "))
# b = int(input("b: "))
# c = int(input("c: "))
# check = (a==b) or (a==c) or (b==c)
# print(check)

# #19#Hech bo‘lmaganda bir jufti o‘zaro qarama-qarshi
# a = int(input("a: "))
# b = int(input("b: "))
# c = int(input("c: "))
# check = (a==-b) or (b==-c) or (b==-c)
# print(check)

# #20#Ushbu sonning barcha raqamlari har xil
# a = int(input("a = "))
# x = a // 100
# y = (a // 10) % 10
# z = a % 10
# check = (x != y) and (x != z) and (y != z)
# print(check)

# #21#Raqamlari ketma-ket o‘suvchi bo‘lib joylashgan”
# a = int(input("a = "))
# x = a // 100
# y = (a // 10) % 10
# z = a % 10
# check = (x < y) and (y < z)
# print(check)

# #22#Raqamlari ketma-ket o‘suvchi yoki kamayuvchi ketma-ketlikda
# a = int(input("a = "))
# x = a // 100
# y = (a // 10) % 10
# z = a % 10
# check = (x < y) and (y < z) or (x>y) and (y>z)
# print(check)

# #23#Sonni chapdan o‘qiganda ham, o‘ngdan o‘qiganda ham bir xil
# a = int(input("a = "))
# x = a // 100
# y = (a // 10) % 10
# z = a % 10
# check = (x == z)
# print(check)

# #24#Ax² + Bx + C = 0 kvadrat tenglama haqiqiy ildizga ega
# a = int(input("a = "))
# b = int(input("b = "))
# c = int(input("c = "))

# d = b ** 2 - 4* a ** c 
# check = (d >= 0)
# print(check)

# #25#Koordinatalari (x, y) bo‘lgan nuqta II chorakda joylashgan
# x = int(input("x: "))
# y = int(input("Y: "))
# check = (x<0) and (y>0)
# print(check)

# #26#Koordinatalari (x, y) bo‘lgan nuqta III chorakda joylashgan
# x = int(input("x: "))
# y = int(input("Y: "))
# check = (x<0) and (y<0)
# print(check)

# #28#Koordinatalari (x, y) bo‘lgan nuqta koordinata o‘qida joylashmagan
# x = int(input("x: "))
# y = int(input("Y: "))
# check = (x==0) or (y==0)
# print(check)

# #29#Nuqta (x, y) to‘g‘ri to‘rtburchakning ichida joylashgan bo‘lishi uchun,
# #uning x koordinatasi x1 va x2 orasida,
# #va y koordinatasi y1 va y2 orasida bo‘lishi kerak.
# x1 = int(input("x1 = "))
# y1 = int(input("y1 = "))
# x2 = int(input("x2 = "))
# y2 = int(input("y2 = "))
# x = int(input("x = "))
# y = int(input("y = "))

# natija = (x1 < x < x2) and (y1 < y < y2)
# print(natija)

# #30# a, b, c tomonli uchburchak teng tomonli bo‘ladi.
# a = int(input("a: "))
# b = int(input("b: "))
# c = int(input("c; "))
# check = (a==b==c)
# print(check)


# #31# a, b, c tomonli uchburchak teng yonli bo‘ladi.
# a = int(input("a: "))
# b = int(input("b: "))
# c = int(input("c; "))
# check = (a==b) or(b==c) or (a==c)
# print(check)

# #32# a, b, c tomonli uchburchak to‘g‘ri burchakli bo‘ladi
# a = int(input("a = "))
# b = int(input("b = "))
# c = int(input("c = "))
# print(a*a + b*b == c*c or a*a + c*c == b*b or b*b + c*c == a*a)

# #33# a, b, c tomonli uchburchak yasash mumkin
# a = int(input("a: "))
# b = int(input("b: "))
# c = int(input("c: "))
# print(a + b > c and a + c > b and b + c > a)

# #34# Berilgan (x, y) maydon oq bo‘lsa — rost
# x = int(input("x: "))
# y = int(input("Y: "))
# check = ((x + y) % 2 == 0)
# print(check)

# #35# Berilgan maydonlar bir xil rangda.
# x1 = int(input("x1 = "))
# y1 = int(input("y1 = "))
# x2 = int(input("x2 = "))
# y2 = int(input("y2 = "))
# print((x1 + y1) % 2 == (x2 + y2) % 2)

# #36# Ruh bir yurishda bir maydondan ikkinchisiga o‘ta oladi
# x1 = int(input("x1 = "))
# y1 = int(input("y1 = "))
# x2 = int(input("x2 = "))
# y2 = int(input("y2 = "))
# check = (x1==x2) or (y1==y2)
# print(check)


# #37# Shoh bir yurishda bir maydondan ikkinchisiga o‘ta oladi.
# x1 = int(input("x1 = "))
# y1 = int(input("y1 = "))
# x2 = int(input("x2 = "))
# y2 = int(input("y2 = "))
# check = (abs(x1 - x2) <= 1 and abs(y1 - y2) <= 1)
# print(check)


# #38# Fil bir yurishda bir maydondan ikkinchisiga o‘ta oladi
# x1 = int(input("x1 = "))
# y1 = int(input("y1 = "))
# x2 = int(input("x2 = "))
# y2 = int(input("y2 = "))
# check = (abs(x1 - x2) == abs(y1-y2))
# print(check)

# #39# Farzin bir yurishda bir maydondan ikkinchisiga o‘ta oladi
# x1 = int(input("x1 = "))
# y1 = int(input("y1 = "))
# x2 = int(input("x2 = "))
# y2 = int(input("y2 = "))
# check = (x1 == x2 or y1==y2 or abs(x1 - x2) == abs(y1-y2))
# print(check)


# #40# Ot bir yurishda bir maydondan ikkinchisiga o‘ta oladi.
# x1 = int(input("x1 = "))
# y1 = int(input("y1 = "))
# x2 = int(input("x2 = "))
# y2 = int(input("y2 = "))
# print((abs(x1 - x2) == 2 and abs(y1 - y2) == 1) or (abs(x1 - x2) == 1 and abs(y1 - y2) == 2))




# alphabet = ('a', 'b', 'c', 'd', 'e', 'f', 'g')

# first_three = alphabet[:3]
# print("birinchi uchta:", first_three)

# last_three = alphabet[-3:]
# print("oxirgi uchta:", last_three)


# names = ['Ali', 'Olim', 'Zarina', 'Jasur']

# for name in names:
#     print(name + " - talaba")
