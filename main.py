from stokage import*
from contacts import*

contacts = []

while True:
    print("\t \t===MENU DE L APPLICATION===")
    print("\t \t 1.Ajouter un contact")
    print("\t \t 2.Lister les contactes")  
    print("\t \t 3.Rechercher un contact") 
    print("\t \t 4.Supprimer un contact")
    print("\t \t 5.Importer un contact ")
    print("\t \t 6.Exporter un contact ") 
    print("\t \t 0.Quitter l application")
    choix = input("\t \t Veuillez faire un choix : ")

    try:
        if choix == "1": 
            nom = input("Nom : ")
            tel = input("Tel : ")
            categorie = input("Categorie : ")
            msg = ajouterContact(contacts , nom , tel , categorie)
            print(msg)
            
        elif choix == "2":
            listerContact(contacts)

        elif choix == "3":
            mot = input("Veuillez saisir le nom : ")
            rechercherContact(contacts , mot)

        elif choix == "4":
            valeur = input("Veuillez saisir le nom : ")
            supprimerContact(contacts , valeur)

        elif choix == "5":
            import_csv(contacts)
            
        elif choix == "6":
            export_csv(contacts)

        elif choix == "0":
            print("Merci a la prochaine")
            break
        else :
            print("Erreur, Ce choix n exite pas")
        
    except Exception as e :
        print("Erreur: ", e)
