from math import pi

def aire(r):
    return pi * r**2

def perimetre(r):
    return 2 * pi * r

if __name__ == "__main__":
    r = float(input("Rayon : "))
    print(aire(r), perimetre(r))
