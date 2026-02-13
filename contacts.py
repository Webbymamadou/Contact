def ajouterContact(contacts , nom , tel , categorie):
    if not tel.isdigit() or len(tel) < 9:
        return "Erreur telephone invalide"
    
    for i in contacts :
        if i[tel] == tel :
            return "Erreur ce numero est deja utiliser"

    contact = {
        "nom" : nom ,
        "tel" : tel,
        "categorie" : categorie 
    }
    contacts.append(contact)
    return "Contact enregistrer avec succes !!"


def listerContact(contacts):
    if not contacts :
        print("Aucun contact")
        return
    
    # trier les noms
    contact_trie = sorted(contacts , key= lambda x: x["nom"].lower())

    for i in contact_trie:
        print(f"{i['nom']} | {i['tel']} | {i['categorie']}")


def rechercherContact(contacts , mot):
    mot = mot.lower()
    trouve = False
    for i in contacts :
        if mot in i['nom'].lower() or mot in i['tel']:
            print(f"{i['nom']} | {i['tel']} | {i['categorie']}")
            trouve = True

        if not trouve:
            print( "Aucun contact trouver")


def supprimerContact(contacts , valeur):
    for c in contacts:
        if c['nom'].lower() == valeur.lower() or c['tel'] == valeur.lower():
            contacts.remove(c)
        print("Contact supprimer avec succes !!")
        return
    print("Introuvable")
        
        