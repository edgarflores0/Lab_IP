numero,binario = 8,"" #el numero que se desea convertir y se asigna un valor al binario como vacio
if numero == 0: print ("0") #si el valor es igual a 0 entonces se pone un cero 
while numero >0: binario,numero = str (numero % 2) + binario, numero // 2 # es la operacion principal 
print (binario) #se da el resultado final