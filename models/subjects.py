import sqlite3
import pathlib
from utils.logger import logging

# Chemin vers la base de données (dossier frère 'database')
chemin_db = pathlib.Path(__file__).parent.parent / 'database' / 'databse.db'

class Subject_models:
    def __init__(self):
        pass

    def ajouter_matière(matiere):
        
        try:
           conn = sqlite3.connect(chemin_db)
           cursor = conn.cursor()
           requete = "INSERT INTO subject (nom) VALUES (?)"
           values = (matiere)
           cursor.execute(requete, values)
           conn.commit()
           print("matiere ajoutée avec succès.")
        except ValueError:
           print("Erreur : Veuillez entrer des données valides.")  

    def lister_matiere(self):
        try:
            conn = sqlite3.connect(chemin_db)
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM subjects")
            return cursor.fetchall()
        
        except Exception as e:
            print("Erreur lors de la récupération des données :", e)
    
    def affecter_prof (self,prof,matiere):
        try:
           conn = sqlite3.connect(chemin_db)
           cursor = conn.cursor()
           requete = "UPDATE subjects  SET id_teachers= ? WHERE nom= ?"
           values = (prof,matiere)
           cursor.execute(requete, values)
           conn.commit()
           print("matiere ajoutée avec succès.")
        except ValueError:
           print("Erreur : Veuillez entrer des données valides.")  

    def supprimer_matiere(self,mat):
        try:
           conn = sqlite3.connect(chemin_db)
           cursor = conn.cursor()
           requete = "DELETE FROM subjects WHERE id_subjects=?"
           values = (mat,)
           cursor.execute(requete, values)
           conn.commit()
           print("matiere supprimer avec succès.")
        except ValueError:
           print("Erreur : Veuillez entrer des données valides.") 
        


