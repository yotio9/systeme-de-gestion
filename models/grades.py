import sqlite3
import pathlib
from utils.logger import logging

# Chemin vers la base de données (dossier frère 'database')
chemin_base = pathlib.Path(__file__).parent.parent / 'database' / 'databse.db'


class Grades_models:
  
    def __init__(self, id_students="",id_subject="", note=""):
       self.id_students=id_students
       self.id_subject=id_subject
       self.note=note

    def ajouter_note(self,id_students,id_subject, note):
       
        try:
             conn = sqlite3.connect(chemin_base)
             c = conn.cursor()
             requete = "INSERT INTO grades (id_students, id_subjects, note) VALUES (?, ?, ?)"
             valeurs=(id_students, id_subject, note)
             c.execute(requete, valeurs)
             conn.commit()
             conn.close()
             print("Note ajoutée avec succès.")
        except ValueError :
          print("Erreur lors de l'ajout de la note :")
          logging.error()



    def affichez_note(self):
        try:
            conn = sqlite3.connect(chemin_base)
            cursor = conn.cursor()
            requete="""
            SELECT students.nom , students.prenom, grades.note, subjects.nom
            FROM grades
            INNER JOIN students ON grades.id_students = students.id_students
            INNER JOIN subjects ON grades.id_subjects =subjects.id_subjects 
            ORDER BY students.id_students ;"""

            cursor.execute(requete)
            return cursor.fetchall()
        except ValueError:        
            print("Affichage échoué !")
            logging.error()     

