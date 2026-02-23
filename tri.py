import os
import shutil

#Dictionnaire contenant les extension et les dossiers a cree
categories={
    ".txt": "Documents",
    ".pdf": "Documents",
    ".jpg": "Images",
    ".png": "Images",
    ".exe": "Logiciels",
    ".zip": "Compressed"
}

#dossier a poartir duquel on veut lancer le tri
dossier=r"C:\Users\BaBaGhu18\Downloads"
elements=os.listdir(dossier)

#Boucle pour parcourir le dossier download et afficher son contenu
for element in elements:
    chemin_complet=os.path.join(dossier, element)
    print(element)
    
    #verifier la veraciter des fichier qu on veut filtrer
    if os.path.isfile(chemin_complet):

        #decoupe les fichier en deux part et utilise l extension pour la cretion d un dossier
        extension=os.path.splitext(element)[1].lower  
        destination=categories.get(extension, "Autres")
        chemin_dossier=os.path.join(dossier, destination)
        os.makedirs(chemin_dossier, exist_ok=True)

        #verifier l existence de l extension dans le dictionnaire et enclenche le deplacement
        if extension in categories:
            ancien_chemin=chemin_complet
            new_chemin=os.path.join(dossier, chemin_dossier)
            shutil.move(ancien_chemin, new_chemin)
            print("succes")
            print(f"[DEBUG] Fichier : {element}")
            print(f"[DEBUG] Extension extraite : {extension}")
            print(f"[DEBUG] Dossier trouvé dans le dictionnaire : {dossier_destination}")
            print(f"[DEBUG] Chemin complet du dossier : {chemin_dossier}\n")
input("✅ Opération terminée. Appuie sur Entrée pour fermer...")