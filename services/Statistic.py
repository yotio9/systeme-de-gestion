from models.Statistic import Statitics_models
from utils.logger import logging

class Statitics_services:
    def best_students_(self):
        print("LE MEILLEURS ELEVES EST : ")
        V=Statitics_models()
        statis=V.best_students_()
        for i in statis:
            print(f"l'eleve {i[0]} {i[1]} est le/la meillieur élève avec {i[2]:1f} de moyenne")
        logging.info("meilleur elve afficher")
                    