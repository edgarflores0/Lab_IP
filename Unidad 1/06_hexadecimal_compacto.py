numero,hexa = 10,"" 
if numero == 0: print ("0")
while numero > 0:
    res = numero % 16
    if res == 10: hexa = str ("A") + hexa
    elif res == 11: hexa = str ("B") + hexa
    elif res == 12: hexa = str ("C") + hexa
    elif res == 13: hexa = str ("D") + hexa
    elif res == 14: hexa = str ("E") + hexa
    elif res == 15:hexa = str ("F") + hexa
else:
   print (hexa)