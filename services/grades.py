from models.grades import Grades_models
from utils.logger import logging

class Grades_services :
    def ajoute_note(self):
          print("Ajouter une note pour un étudiant")
          id_students = int(input("Entrez l'ID de l'étudiant : "))
          id_subject =int(input("Entrez l' id matière : ")) 
          note = float(input("Entrez la note : "))
          if note >20 or note<0 :
            logging.error(f"Échec de l'ajout : Note {note} invalide pour l'étudiant {id_students}")
            
          
            for handler in logging.getLogger().handlers:
                handler.flush()
            
           
            raise ValueError("note invalide")
      
          V= Grades_models()
          V.ajouter_note(id_students,id_subject,note)
          logging.info("note ajouter")

    def afficher_note(self):
        print(' Afficher Les Notes')
        recherche=Grades_models()
        grade=recherche.affichez_note()
        for recherches in grade:
            print(f" l'eleve {recherches[0]} {recherches[1]} a eu {recherches[2]} en {recherches[3]})")
        logging.info('notes afficher')    
