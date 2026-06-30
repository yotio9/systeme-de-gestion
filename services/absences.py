from utils.logger import logging
from  models.absences import Absences_models
class Absences_services:

   
    def ajouter_absences(self):
       print("Ajouter une absence")
       id_etudiant = input("ID de l'étudiant : ")
       date_absence = input("Date de l'absence : ")
       statut = input("Statut de l'absence (justifiée/non justifiée) : ")
       V=Absences_models()
       V.ajouter_absence(id_etudiant,date_absence,statut)
       logging.info("Absences  ajouter")

          
    
    def afficher_absences(self):
        print("Afficher les absences")
        recherche=Absences_models()
        absences = recherche.afficher_absences()
        for recherches in absences:
            print(recherches)
        logging.info("Absences afficher")    

    def supprimer_absences(self):
        print("SUPPRESSION ABSENCES")
        V=input("l'id de l'absence?")
        X=Absences_models()
        X.supprimer_absensces(V)
        logging.info("Absences supprimer") 

    def modifier_absences(self):
        print(' que voulez vous modifier ?')
        print('1-date')
        print('2-status')
        V=int(input("votre choix: "))
        X=Absences_models()
        X.modifier_absences(V) 
        logging.info("Absences modifier")

             



