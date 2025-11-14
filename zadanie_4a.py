gol= int(input("Podaj ilosc zdobytych goli: "))
gol_pkt= gol*10
if gol>=5:
    bonus=5
    print("Liczba punktow za gole:", gol_pkt+bonus)
elif gol>=10:
    bonus=10
    print("Liczba punktow za gole:", gol_pkt+bonus)
elif gol<5:
    bonus=0
    print("Liczba punktow za gole:", gol_pkt+bonus)