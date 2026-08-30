numero = int(input("leer numero"))
es_primo = True
a = 0
b = 1
siguiente = {}
if numero <= 1:
    es_primo = False
else:
    i = 2
while i < numero:
    if numero % i == 0:
        es_primo = False
        break
    i = 1 + i
if es_primo:
    print("El numero es primo")
    while a < numero:
        siguiente = a + b
        a = b
        b = siguiente
        break
    if a == numero:
        print("El numero es Fibonacci")
    else:
        print("El numero no es Fibonacci")
else:
    print("El numero no es primo")