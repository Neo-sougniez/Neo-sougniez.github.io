from ipaddress import IPv4Interface

adresse = IPv4Interface(input("Adresse IPv4 avec préfixe : "))
print("Réseau :", adresse.network.network_address)
print("Masque :", adresse.network.netmask)
print("Broadcast :", adresse.network.broadcast_address)
