from models.teachers import Professeur_models
from services.users import Utilisateurs_services
from utils.logger import logging

class Professeur_services:

    def ajouter_professeur(self):
        print('AJOUTER UN PROFFESSEUR')
        userS = Utilisateurs_services()
        user = userS.ajouter_user()
        nom = user[0]
        users_id = user[1]
        matiere = input('Entrer la matière : ')
        V=Professeur_models()
        V.ajouter_professeur(nom,matiere,users_id)
        logging.info("professeur ajouter") 
    
    def afficher_professeur(self):
        print('AFFICHER LES PROFFESSEURS')
        V=Professeur_models()
        ligne=V.afficher_professeur()
        for i in ligne:
                    print(f" {i[0]} mr/mdm {i[1]} prof de {i[2]}")
        logging.info("professeur afficher")

    def modifier_professeur(self):
        print('MODIFIER UN PROFFESSEUR')
        print(' que voulez vous modifier 1-nom  2-matière')
        W=int((input("votre choix: ")))
        V=Professeur_models()
        V.modifier_professeur(W) 
        logging.info("professeur modifier") 

    def supprimer_professeur(self):
         print('SUPPRIMER UN PROFESSEUR')
         supp=input("quel est l'id du professeur?: ")
         V=Professeur_models()
         V.supprimer_professeur(supp)
         logging.info("professeur supprimer")                  
            