import pathlib
import sqlite3
from utils.logger import logging

chemin_db = pathlib.Path(__file__).parent.parent / 'database' / 'databse.db'

class Statitics_models :
   def best_students_(self):
    try:
        conn = sqlite3.connect(chemin_db)
        cursor = conn.cursor()
        requete = """
         SELECT 
         students.nom, 
         students.prenom, 
         AVG(grades.note) AS moyenne_la_plus_haute
         FROM grades 
         INNER JOIN students ON grades.id_students = students.id_students
         GROUP BY grades.id_students
         ORDER BY moyenne_la_plus_haute DESC LIMIT 1;
        
           """
        cursor.execute(requete)
        return cursor.fetchall()
        
    
                    
    except sqlite3.Error as e: # Remplacement de ValueError par l'erreur SQL appropriée
        print(f'Échec de la récupération des notes : {e}')
        logging.error()
    return 
  