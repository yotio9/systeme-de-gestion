import pathlib
import sqlite3
from utils.logger import logging
chemin_base = pathlib.Path(__file__).parent.parent / 'database' / 'databse.db'

class Professeur_models:
      
    
    def __init__(self, nom="", matiere="", ):
        
        self.nom = nom
        self.matiere = matiere
       

    def ajouter_professeur(self,nom,matiere,users_id): 
       
        
      
            
            
            try:
                conn = sqlite3.connect(chemin_base)
                cursor = conn.cursor()
                requete = "INSERT INTO teachers (nom, matiere, users_id) VALUES (?, ?,?)"
                valeurs=(nom, matiere,users_id)
                cursor.execute(requete, valeurs)
                conn.commit()
                conn.close()
                print(" professeur ajout!")
            except Exception as e:        
                print(" Erreur lors de l'insertion des données :", e) 
                logging.error()     
    def afficher_professeur(self):
        
        try:
            conn = sqlite3.connect(chemin_base)
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM teachers")
            return cursor.fetchall()
        
        except Exception as e:
            print("Erreur lors de la récupération des données :", e)
            logging.error()
    
    
    def modifier_professeur(self,W):
        
        if W==1:
            new_nom = input('Entrer le nom : ')
            V= int(input("Entrer l'ID : "))
            try:
                conn = sqlite3.connect(chemin_base)
                cursor = conn.cursor()
                requete = "UPDATE teachers SET nom = ? WHERE id_teachers = ?"
                valeurs=(new_nom, V)
                cursor.execute(requete, valeurs)
                conn.commit()
                conn.close()
                print(" Étudiant modifié en base de données !")
            except ValueError as e:        
                print(" Erreur lors de la modification des données :", e)
                logging.error()
        elif W==2:
            new_matiere = input('Entrer la matière : ')
            V= int(input("Entrer l'ID : "))
            try:
                conn = sqlite3.connect(chemin_base)
                cursor = conn.cursor()
                requete = "UPDATE teachers SET matiere = ? WHERE id_teachers = ?"
                valeurs=(new_matiere, V)
                cursor.execute(requete, valeurs)
                conn.commit()
                conn.close()
                print(" Étudiant modifié en base de données !")
            except ValueError as e:        
                print(" Erreur lors de la modification des données :", e) 
                logging.error()   
        
        

    def supprimer_professeur(self,supp):
     
      try:
            conn = sqlite3.connect(chemin_base)
            cursor = conn.cursor()
            requete = "DELETE FROM teachers WHERE id_teachers = ?"
            valeurs=(supp,)
            cursor.execute(requete, valeurs)
            conn.commit()
            conn.close()
            print(" proffeseur supprimé !")
      except ValueError as e:        
            print(" Erreur lors de la suppression des données :", e)
            logging.error()


