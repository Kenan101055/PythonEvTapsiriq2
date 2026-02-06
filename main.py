# Homework

# 1. İstifadəçi inputdan saniyə daxil edir.
# O saniyənin neçə saat neçə dəq və neçə saniyə olduğunu tapın.
# Məsələn input -> 3665, output -> 1 saat 1 dəqiqə 5 saniyə 
a = int(input("saniye daxil et:"))
b=a//3600
c=a%3600//60
d= a%3600%60
print(f"{b} Saat; {c} Dəqiqə; {d} Saniyə;")
# 2. 3 rəqəmli ədəd daxil edilir. Ədədin rəqəmlərinin cəmini tapın.
aa=int(input("3 reqemli eded daxil et:"))
bb=aa//100
cc=aa%100//10
dd=aa%100%10
print(f"Ededlerin cemi:{bb+cc+dd}")
# 3. Istifadəçi məbləğ, faiz və il daxil edir. 
# Kredit hesablayırsız. Faiz hər ay üzərinə gəlir məsələn
# məbləğ 100 faiz 10 dursa. 1 ci ay 110 2 ci ay 121 3 cü ay 133 edir
# yekunda nə qədər ödəyəcək tapın.
aaa=int(input("Mebleg:"))
bbb=int(input("Faiz:"))
ccc=float(input("Il:"))
ddd=aaa*((1+bbb/100)**(ccc*12))
print("Odenilecek pul:",int(round(ddd,1)))
# 4. 3 rəqəmli ədəd daxil edilir. Onu tərsinə çevirən proqram yazın.
# 379 yazılır ekrana 973 çıxmalıdır.
aaaa=int(input("3 reqemli eded daxil et:"))
bbbb=aaaa//100
cccc=aaaa%100//10
dddd=aaaa%100%10
print(f"Ededlerin tersi:{dddd}{cccc}{bbbb}")