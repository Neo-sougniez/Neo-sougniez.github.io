def ipv4_valide(ip):
    parties = ip.split(".")
    return len(parties) == 4 and all(p.isascii() and p.isdigit() and 0 <= int(p) <= 255 for p in parties)

if __name__ == "__main__":
    print(ipv4_valide(input("Adresse IPv4 : ")))
