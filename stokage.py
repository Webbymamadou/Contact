import csv

def export_csv(contacts , fichier = "contacts.csv"):
    try:
        with open(fichier , "w" , newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["nom", "tel", "categorie"])
            for c in contacts:
                writer.writerow([c['nom'], c['tel'] ,c['categorie']])
                print("Export reuissi !!")
    except Exception as e :
        print("Erreur de export : ", e)


def import_csv(contacts , fichier = "contacts.csv"):
    try:
        with open(fichier , "r") as f :
            reader = csv.DictReader(f)
            for row in reader:
                contacts.append(row)
                print("Import reuissi !!")
    except FileNotFoundError:
        print("Fichier introuvable")



