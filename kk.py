import random
operatorler=["+","-","*","/","**","//"]
operator=random.sample (operatorler,3)
soru=soru=str(random.randint(1,10)),operator[0],str(random.randint(1,10)),operator[1],str(random.randint(1,10))

print(type(soru))
print(soru)
ayirici=""
soru=ayirici.join(soru)
print(soru)

cevap=int(input("cevabınızı giriniz"))

sonuc=eval(soru)
if sonuc==cevap:
    print("Tebrikler doğru cevap")
else:
    print(f"Cevabınız yanlış,Doğru cevap { sonuc} olacak")
