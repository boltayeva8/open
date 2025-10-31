#1
kopyuralar = [100000, 50000, 20000, 5000, 100]
summ = int(input("Yechmoqchi bo'lgan summangizni kiriting (ming so'mda): "))
if summ % 1000 != 0:
    print("Iltimos, summani 1000 so'mga karrali qilib kiriting")
else: 
    print("\nKopyuralar taqsimoti: ")
    for kopyura in kopyuralar:
    soni = summ // kopyura
    if soni > 0:
    print(f"{soni} ta {kopyura} so'mlik")
    summ == summ % kopyura
if summ == 0:
    print("\n Pul muvaffaqiyatli taqsimlandi!")
        
        
        
            