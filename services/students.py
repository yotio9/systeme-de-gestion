from models.students import Etudiant_models
from services.users import Utilisateurs_services
from utils.logger import logging

class Etudiant_services:

    def ajouter_etudiant(self):
        print(" AJOUTER UN ETUDIANT")
        userS = Utilisateurs_services()
        user = userS.ajouter_user()
        
        nom = user[0]
        users_id = user[1]
        matricule = input("Entrer le matricule : ")
        prenom = input("Entrer le prenom : ")
        age = int(input("Entrer l'âge : "))
        classe = input("Entrer la classe : ")

        V=Etudiant_models()

        V.ajouter_etudiant(matricule,nom,prenom,classe,age,users_id)
        logging.info("etudiant ajouter")


    def afficher_etudiant(self):
          print('Afficher les Etudiant')
          recherche=Etudiant_models()
          etudiant= recherche.afficher_etudiant()
          for i in etudiant:
               print(f"{i}")
          logging.info("etudiant afficher")     
    
    def supprimer_etudiant(self):
        print(" SUPPRIMER UN ETUDIANT")
        W= input("Entrer l'id de l'étudiant à supprimer : ")
        V=Etudiant_models()
        V.supprimer_etudiant(W)
        logging.info("etudiant supprimer ")

    def modifier_etudiant(self):
         print("MODIFIER UN ETUDIANT") 
         W= input("Que voulez-vous modifier ? 1-matricule, 2-nom, 3-prenom, 4-age, 5-classe : ")
         V= Etudiant_models()
         V.modifier_etudiant(W)
         logging.info("etudiant modifier")
            
