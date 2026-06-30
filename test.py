import sqlite3
#from services.absences import Absences_services
from services.grades import Grades_services
#from services.students import Etudiant_services
#from services.teachers import Professeur_services
#from services.Statistic import  Statitics_services
#from services.subjects import Subject_services
from services.users import Utilisateurs_services

re=Grades_services()
ra=re.ajoute_note()
print(ra)