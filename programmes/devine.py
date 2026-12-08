from random import randint
secret = randint(0, 100)
essais = 0
nombre = -1
while nombre != secret:
    nombre = int(input("Votre proposition : "))
    essais += 1
    if nombre < secret:
        print("Plus grand")
    elif nombre > secret:
        print("Plus petit")
print("Bien joué, vous avez fait", essais, "essais")
