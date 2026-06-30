import logging
from pathlib import Path


dossier_logs = Path(__file__).resolve().parent.parent / "logs"
chemin_log = dossier_logs / "app.log"

logging.basicConfig(
    level=logging.DEBUG,  
    filename=chemin_log,
    filemode='a',
    format='%(asctime)s - %(levelname)s - %(message)s',
    
)


if __name__ == "__main__":
    logging.debug("la fonction a bien ete executer")   
    logging.info("message d'information")                 
    logging.warning("attention il y a un probleme")       
    logging.error("une erreur est survenue")              
    logging.critical("une erreur critique est survenue")  