a = 8
b = 10
c = 10

#Inicio de impresiones

print("Son iguales" + str(a==b))
print("<a> es menor que <b>" + str(a<b))
print("<a> es mayor que <b>" + str(a>b))
print("<a> es menor o es igual que <b>" + str(a<=b))
print("<a> es meyor o es igual que <b>" + str(a>=b))
print("<a> es diferente que <b>" + str(a!=b))

#Utilizando comparadores logico <and>

print("Si <a> es menor que <b> y <a> es menor que <c>: " + str(a<b and a<c))

#Utilizando comparadores logico <or>

print("Si <a> es menor que <b> y <a> es menor que <c>: " + str(a<b or a<c))

