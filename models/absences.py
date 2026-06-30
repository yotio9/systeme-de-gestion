import pathlib
import sqlite3
from utils.logger import logging
chemin_db = pathlib.Path(__file__).parent.parent / 'database' / 'databse.db'

class Absences_models :
    def __init__(self,abcences=""):
        self.absences = abcences
        
    def ajouter_absence(self, id_etudiant, date_absence, statut):
      
       try:
           conn = sqlite3.connect(chemin_db)
           cursor = conn.cursor()
           requete = "INSERT INTO absences (id_students, date, status) VALUES (?, ?, ?)"
           values = (id_etudiant, date_absence, statut)
           cursor.execute(requete, values)
           conn.commit()
           print("Absence ajoutée avec succès.")
       except ValueError:
           print("Erreur : Veuillez entrer des données valides.")
           logging.error()    
    
    def afficher_absences(self):
        try:
            conn = sqlite3.connect(chemin_db)
            cursor = conn.cursor()
            requete = "SELECT * FROM absences"
            cursor.execute(requete)
           
            return cursor.fetchall()
            
            
        except ValueError:
            print("Erreur : Impossible d'afficher les absences.")
            logging.error()  

    def supprimer_absensces(self,V):
        try:
           conn = sqlite3.connect(chemin_db)
           cursor = conn.cursor()
           requete = "DELETE FROM absences  WHERE id_absensce= ?"
           values = (V,)
           cursor.execute(requete, values)
           conn.commit()
           print("Absence ajoutée avec succès.")
        except ValueError:
           print("Erreur : Veuillez entrer des données valides.")
           logging.error()


    def modifier_absences(self,V) :
        if V==1 :
            print('--MODIFIER DATE--')
            new_date=input("nouvelle date: ")
            W=input('l id absences?: ') 
            try:
                conn = sqlite3.connect(chemin_db)
                cursor = conn.cursor()
                requete=("UPDATE absences SET date =?  WHERE id_absences= ? ")
                values = (new_date,W)
                cursor.execute(requete, values)
                conn.commit()
                print("Absence modifié avec succès.")
            except ValueError:
             print("Erreur : Veuillez entrer des données valides.")
        elif V==2 :
            print('--MODIFIER STATUS--')
            new_status=input("nouveau status")
            W=int(input("l'id absence: "))
            try:
                conn = sqlite3.connect(chemin_db)
                cursor = conn.cursor()
                requete=("UPDATE absences SET status =?  WHERE id_absences= ? ")
                values = (new_status,W)
                cursor.execute(requete, values)
                conn.commit()
                print("Absence modifié avec succès.")
            except ValueError:
             print("Erreur : Veuillez entrer des données valides.")
             logging.error()

