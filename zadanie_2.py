x = float(input("Podaj liczbe x: "))
y = float(input("Podaj liczbe y: "))
z = float(input("Podaj liczbe z: "))
if x>y and x>z and y>z:
    print(x,y,z)
elif x>y and x>z and z>y:
    print(x,z,y)
elif y>x and y>z and x>z:
    print(y,x,z)
elif y>x and y>z and z>x:
    print(y,z,x)
elif z>x and z>y and x>y:
    print(z,x,y)
elif z>y and z>x and y>x:
    print(z,y,x)