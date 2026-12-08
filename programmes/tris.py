def tri_selection(liste):
    for i in range(len(liste)):
        m = min(range(i, len(liste)), key=lambda j: liste[j])
        liste[i], liste[m] = liste[m], liste[i]
    return liste

def tri_insertion(liste):
    for i in range(1, len(liste)):
        x = liste[i]
        j = i - 1
        while j >= 0 and liste[j] > x:
            liste[j+1] = liste[j]
            j -= 1
        liste[j+1] = x
    return liste

def tri_bulle(liste):
    for i in range(len(liste)-1, 0, -1):
        for j in range(i):
            if liste[j] > liste[j+1]:
                liste[j], liste[j+1] = liste[j+1], liste[j]
    return liste

if __name__ == "__main__":
    print(tri_selection([8,3,5,2,9,4]))
