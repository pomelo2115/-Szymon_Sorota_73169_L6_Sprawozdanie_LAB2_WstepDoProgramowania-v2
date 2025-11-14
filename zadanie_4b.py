gol=int(input("Podaj ilosc zdobytych goli: "))
gol_pkt=gol*10
if gol>=10:
    bonus=15
elif gol>=5:
    bonus=5
else:
    bonus=0

suma_pkt=gol_pkt+bonus
print("Liczba punktów gole: " , gol_pkt)
print("Liczba punktów bonusowych: " , bonus)
print("Całkowita liczba punktów to: " ,suma_pkt)