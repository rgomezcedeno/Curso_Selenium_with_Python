#Creando Lista
lenguajes=["php","java","javascript",]

#Validando lista
print("Lenguaje seleccionado: " + lenguajes[2])

#Asignando valor a una posicion de la lista
lenguajes[2] = "Django"

#Validando lista
print("Lenguaje " + lenguajes[2])

#Agrenado nuevo valor a la lista
lenguajes.append("Groovy")

#Validando lista
print(lenguajes)

#Eliminando valor especifico de la lista
lenguajes.remove("java")

#Validando lista
print(lenguajes)