from models.subjects import Subject_models
from utils.logger import logging

class Subject_services :
    def ajouter_matiere(self):
     print("   AJOUTER MATIERE  ")
     matiere=input(" entrer: matiere")
     V=Subject_models()
     V.ajouter_matière(matiere)
     logging.info("matiere ajouter")

    def lister_matiere(self) :
     print('LISTE DES MATIERES')  
     V=Subject_models()
     matiere=V.lister_matiere()
     for i in matiere:
        print (i[1])
     logging.info("matiere lister")

    def affecter_prof(self):
      print('AFFECTER PROFS')
      prof=int(input('id du prof: '))
      matiere=input("entrer mateire: ")
      V=Subject_models()
      V.affecter_prof(prof,matiere)
      logging.info("matiere affecter")
      
    def supprimer_matiere():
      print(' SUPPRIMER MATIERE')
      mat=input("l'id de la matiere")
      V=Subject_models()
      V.supprimer_matiere(mat)
      logging.info("professeur ajouter")
           