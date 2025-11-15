def topla(a,b):
    return a+b

def cix(a, b):
    return a-b

def vur(a, b):
    return a * b

def bol (a, b):
    if b == 0:
        return "Sifira bolmek olmaz!"
    return a / b

def qaliq (a, b):
    if b == 0:
        return "Sifira bolmek olmaz!"
    return a % b

def quvvet(a, b):
    return a ** b

def ortalama():
    n=int(input("Nece eded daxil edeceksiniz? "))
    cem = 0
    for i in range(n):
        eded = float(input(f"{i+1}.ededi daxil edin: "))
        cem += eded
    return cem / n
def menyu():
    print("\n--- MiNi KALKULYATOR ---")
    print("1. toplama")
    print("2. cixma")
    print("3. vurma")
    print("4. bolme")
    print("5. qaliq tapma (modulus)")
    print("6. quvvete yukseltme")
    print("7.ededlerin ortalanmasini tap")
    print("8.Cixis")
while True:
    menyu()
    secim = input("Emeliyyati secin (1-8): ")
    if secim == "8":
        print("Proqramdan cixilir...")
        break
    elif secim == "7":
        print("Ortalama =", ortalama())
    elif secim in ["1", "2", "3", "4", "5", "6"]:
        a= float(input("Birinci ededi daxil edin:"))
        b= float(input("Ikinci ededi daxil edin:")) 

        if secim =="1":
            print("Netice: ", topla(a,b))
        elif secim=="2":
            print("Netice:", cix(a,b))
        elif secim=="3":
            print("Netice:", vur(a,b))
        elif secim=="4":
            print("Netice:", bol(a,b))
        elif secim=="5":
            print("Netice:", qaliq(a,b))
        elif secim=="6":
            print("Netice:", quvvet(a,b))
        
    else:
        print("Yanlis secim! Zehmet olmasa 1-8 arasi bir reqem secin.")
      
    
    
                 