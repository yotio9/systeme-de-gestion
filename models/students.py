import sqlite3
import pathlib 
from utils.logger import logging
chemin_base = pathlib.Path(__file__).parent.parent / 'database' / 'databse.db'

class Etudiant_models:
    def __init__(self, nom="", prenom="", age=0, matricule="", classe="", role=""):
        self.nom = nom
        self.prenom = prenom
        self.age = age
        self.matricule = matricule
        self.classe = classe
        self.role = role

    def ajouter_etudiant(self,matricule,nom,prenom,classe,age,users_id):
        
    
        try:
            conn = sqlite3.connect(chemin_base)
            cursor = conn.cursor()
            requete = "INSERT INTO students (matricule, nom, prenom, age, classe,users_id) VALUES (?, ?, ?, ?, ?,?)"
            valeurs = (matricule, nom, prenom, age, classe,users_id)
            cursor.execute(requete, valeurs)
            conn.commit()
            conn.close()
            print(" Étudiant ajouté en base de données !")
        except ValueError:        
            print(" insertion échouée !")
            logging.error()


    def afficher_etudiant(self):
        
        try:
            conn = sqlite3.connect(chemin_base)
            cursor = conn.cursor()
            requete="SELECT * FROM students"
            cursor.execute(requete)
            return cursor.fetchall()
    
        except ValueError:        
            print(" Affichage échoué !")
            logging.error() 


    def supprimer_etudiant(self,W):
        
        try:
            conn = sqlite3.connect(chemin_base)
            cursor = conn.cursor()
            cursor.execute("DELETE FROM students WHERE id_studends = ?", (W,))
            conn.commit()
            conn.close()
            print(" Étudiant supprimé de la base de données !")
        except ValueError:        
            print(" Suppression échouée !")
            logging.error() 


    def modifier_etudiant(self,W):
       
        if W == "1":
            matricule = input("Entrer le nouveau matricule : ")
            id_etudiant = int(input("Entrer l'id de l'étudiant à modifier : "))
            try:
                conn = sqlite3.connect(chemin_base)
                cursor = conn.cursor()
                requete = "UPDATE students SET matricule = ? WHERE id_students = ?"
                valeurs = (matricule, id_etudiant)
                cursor.execute(requete, valeurs)
                conn.commit()
                conn.close()
                print(" Modification reussis!")
            except ValueError:        
                print(" Modification échouée !")
                logging.error()
        elif W == "2":
            nom = input("Entrer le nouveau nom : ")
            id_etudiant = int(input("Entrer l'id de l'étudiant à modifier : "))
            try:
                conn = sqlite3.connect(chemin_base)
                cursor = conn.cursor()
                requete = "UPDATE students SET nom = ? WHERE id_students = ?"
                valeurs = (nom, id_etudiant)
                cursor.execute(requete, valeurs)
                conn.commit()
                conn.close()
                print(" Modification reussis!")
            except ValueError:        
                print(" Modification échouée !")
                logging.error()
        elif W == "3":
            prenom = input("Entrer le nouveau prenom : ")
            id_etudiant = int(input("Entrer l'id de l'étudiant à modifier : "))
            try:
                conn = sqlite3.connect(chemin_base)
                cursor = conn.cursor()
                requete = "UPDATE students SET prenom= ? WHERE id_students = ?"
                valeurs = (prenom, id_etudiant)
                cursor.execute(requete, valeurs)
                conn.commit()
                conn.close()
                print(" Modification reussis!")
            except ValueError:        
                print(" Modification échouée !")
                logging.error()
        elif W == "4":
            age = int(input("Entrer le nouvel âge : "))
            id_etudiant = int(input("Entrer l'id de l'étudiant à modifier : "))
            try:
                conn = sqlite3.connect(chemin_base)
                cursor = conn.cursor()
                requete = "UPDATE students SET age = ? WHERE id_students = ?"
                valeurs = (age, id_etudiant)
                cursor.execute(requete, valeurs)
                conn.commit()
                conn.close()
                print(" Modification reussis!")
                
            except ValueError:        
                print(" Modification échouée !")
                logging.error()
        elif W == "5":
            classe = int(input("Entrer la nouvelle classe : "))
            id_etudiant = input("Entrer l'id de l'étudiant à modifier : ")
            try:
                conn = sqlite3.connect(chemin_base)
                cursor = conn.cursor()
                requete = "UPDATE students SET classe = ? WHERE id_students = ?"
                valeurs = (classe, id_etudiant)
                cursor.execute(requete, valeurs)
                conn.commit()
                conn.close()
                print(" Modification reussis!")
                
            except ValueError:        
                print(" Modification échouée !")
                logging.error()
        else:
            print(" Choix invalide !")        



