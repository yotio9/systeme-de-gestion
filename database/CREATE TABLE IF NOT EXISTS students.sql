mport sqlite3
#from services.absences import Absences_services
#from services.grades import Grades_services
#from services.students import Etudiant_services
#from services.teachers import Professeur_services
#from services.Statistic import  Statitics_services
chemain_base='database/databse.db'

conn = sqlite3.connect(chemain_base)
cursor = conn.cursor()

cursor.execute("ALTER TABLE users ADD email VARCHAR(50)")
conn.commit()
conn.close()