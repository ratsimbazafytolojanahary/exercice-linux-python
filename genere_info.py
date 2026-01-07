import datetime
import getpass


date_actuelle = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
nom_user = getpass.getuser()

with open("rapport.txt", "w") as f:
    f.write(f"Rapport généré le {date_actuelle} par l'utilisateur {nom_user} \n")
    
print("Le fichier rapport.txt a été créé.")