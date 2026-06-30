from models.users import Utilisateur_models
from utils.logger import logging

class Utilisateurs_services:

    def ajouter_user(self):
        print(' CREER USERS')
        name=input('nom: ')
        role=input('role: ')
        mot_de_passe=input('mot de passe: ')
        email=input('email: ')
        # retourner le nom et l'id de l'user
        # [0] = nom
        # [1] = id de l'user
        userM = Utilisateur_models()
        # récupération de l'id de l'user après création
        user_id = userM.ajouter_user(name,role,mot_de_passe,email)
        logging.info("user ajouter")
        return (name, user_id)
    

    def afficher_user(self):
        print(" AFFICHER USERS")
        V=Utilisateur_models()
        user=V.afficher_user()
        for utilisateur in user:
            print(utilisateur)
        logging.info("users afficher")


    def modifier_user(self)  :
        print( "MODIFICATION USERS")
        print (' quel partie ?')
        print('1-nom; 2- role; 3-mot de passe; 4-email  ;')
        W=int((input("votre choix: ")))
        X=Utilisateur_models()
        X.modifier_user(W)
        logging.info("users modifier")

    def supprimer_user(self)   :
        print(" SUPPRIMER USERS ")
        W=int(input("l'id users?: "))
        X=Utilisateur_models()
        X.supprimer_user(W)
        logging.info("users supprimer")


    
    def verifier_connexion(self):
        #verification de l'user dans la base avec email et mot de passe
        motpass=input('entrer mot de passe: ')
        email=input("entrer email:")
        V=Utilisateur_models()
        resultat=V.verifier_connexion(email, motpass)
        message = f"Bienvenue utilisateur {resultat[1]} vous êtes un {resultat[2]}"
        role = resultat[2] # On extrait le rôle (ex: 'users' ou 'professeur')
        logging.info(f' connection de {resultat[1]} {resultat[2]}')
        return message ,role
    
