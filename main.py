import sqlite3
import logging
from utils.logger import logging
from services.absences import Absences_services
from services.grades import Grades_services
from services.students import Etudiant_services
from services.teachers import Professeur_services
from services.Statistic import Statitics_services
from services.subjects import Subject_services
from services.users import Utilisateurs_services

chemin_base = "database/databse.db"

print("-------------------------------------------------")
print("-----      BIENVENUE SUR LA PLATEFORME       ----")
print("-----              DE L'ECOLE            --------")
print("-------------------------------------------------")
print(" ")
print("                    Accuielle                    ")
print("1-S'enregistrer ou 2-Se connecté")
V = int(input(" votre choix : "))
if V == 1:
    print("vous etes ?")
    print("1-Etudiant")
    print("2-professeur")
    W = int(input("votre choix: "))
    if W == 1:
        re = Etudiant_services()
        ra = re.ajouter_etudiant()
    elif W == 2:
        re = Professeur_services()
        ra = re.ajouter_professeur()
    else:
        print("nombre invalide")


elif V == 2:
    re = Utilisateurs_services()
    message, role = re.verifier_connexion()
    print(message)
    if role in ["etudiant", "student"]:
        print("------------------------------------------")
        print(" ----BIENVENUE DANS L'ESPACE ETUDIANTS ----")
        print("------------------------------------------")
        print("quelle est votre requete")
        print("1-voir note")
        print("2- voir absences")
        print("3- ")
        W = int(input("votre choix: "))
        if W == 1:
            note = Grades_services()
            note.afficher_note()
        elif W == 2:
            abc = Absences_services()
            abc.afficher_absences()

        # Ajoutez ici le code pour les étudiants (ex: ra = Etudiant_services().menu())

    elif role in ["professeur","proffesseur"]:
        print("------------------------------------------")
        print(" ----BIENVENUE DANS L'ESPACE PROFESSEURS ----")
        print("------------------------------------------")
        print("quelle est votre requete")
        print("1-ajouter note etudiant")
        print("2-modifier note etudiant")
        print("3-ajouter absences etudiant")
        print("4-lister les étudiants")
        W = int(input("votre choix"))
        if W == 1:
            X = Etudiant_services()
            X.ajouter_etudiant()
        elif W == 2:
            X = Etudiant_services()
            X.modifier_etudiant()
        elif W == 3:
            X = Absences_services()
            X.ajouter_absence()
        elif W == 4:
            X = Absences_services()
            X.afficher_absences()
        # Ajoutez ici le code pour les professeurs
    elif role == "admin":
        print("------------------------------------------")
        print(" ----BIENVENUE DANS L'ESPACE ADMIN ----")
        print("------------------------------------------")
        print("")
        print("quelle est votre requete")
        print("")
        print("1-gerer users")
        print("2-gerer etudiant")
        print("3-gerer absensce etudiant")
        print("4-gerer profeseur")
        print("5-Gerer matiere")
        print("6- afficher le meilleur eleve")

        W = int(input("votre choix: "))
        if W == 1:
            print("------------------------------------------")
            print("----   BIENVENUE DANS L'ESPACE ADMIN  ----")
            print("------------------------------------------")
            print("                GERER USERS               ")
            print("quel est votre requete")
            print("1-ajouter users")
            print("2-modifier users")
            print("3-afficher users ")
            print("4-supprimer users")
            X = int(input("votre choix"))
            if X == 1:
                C = Utilisateurs_services()
                C.ajouter_user()
            elif X == 2:
                C = Utilisateurs_services()
                C.modifier_user()
            elif X == 3:
                C = Utilisateurs_services()
                C.afficher_user()
            elif X == 4:
                C = Utilisateurs_services()
                C.supprimer_user()

        elif W == 2:
            print("------------------------------------------")
            print("----   BIENVENUE DANS L'ESPACE ADMIN  ----")
            print("------------------------------------------")
            print("                GERER ETUDIANT              ")
            print("quel est votre requete")
            print("")
            print("1-ajouter etudiant")
            print("2-modifier etudiant")
            print("3-supprimer etudiant")
            print("4-lister etudiant")
            V = int(input("votre choix"))
            if V == 1:
                c = Etudiant_services()
                c.ajouter_etudiant()
            elif V == 2:
                c = Etudiant_services()
                c.modifier_etudiant()
            elif V == 3:
                c = Etudiant_services()
                c.supprimer_etudiant()
            elif V == 4:
                c = Etudiant_services()
                c.afficher_etudiant()
        elif W == 3:
            print("------------------------------------------")
            print("----   BIENVENUE DANS L'ESPACE ADMIN  ----")
            print("------------------------------------------")
            print("          GERER ABSENSCES ETUDIANT        ")
            print("quel est votre requete ?")
            print("1-ajouter absences")
            print("2-modifier absences")
            print("3-afficher absences")
            print("4-supprimez absences")
            print("   ")
            V =int( input("votre choix?: "))

            if V == 1:
                c = Absences_services()
                c.ajouter_absences()
            elif V == 2:
                c = Absences_services()
                c.modifier_absences()
            elif V == 3:
                c = Absences_services()
                c.afficher_absences()
            elif V == 4:
                c = Absences_services()
                c.supprimer_absences()

        elif W == 4:
            print("------------------------------------------")
            print("----   BIENVENUE DANS L'ESPACE ADMIN  ----")
            print("------------------------------------------")
            print("                GERER PROFESSEUR               ")
            print("quel est votre requete")
            print("1-ajouter professeur")
            print("2-modifier professeur")
            print("3- afficher professeur")
            print("4-supprimer professeur")
            V=int(input('votre choix: '))
            if V == 1:
                c = Professeur_services()
                c.ajouter_professeur()
            elif V == 2:
                c = Professeur_services()
                c.modifier_professeur()
            elif V == 3:
                c = Professeur_services()
                c.afficher_professeur()
            elif V == 4:
                c = Professeur_services()
                c.supprimer_professeur()

        elif W == 5:
            print("------------------------------------------")
            print("----   BIENVENUE DANS L'ESPACE ADMIN  ----")
            print("------------------------------------------")
            print("                GERER MATIERE         ")
            print("1-ajouter matiere")
            print("2-affecter matiere")
            print("3-afficher matiere")
            print("supprimez matiere")
            V = int(input("votre choix"))
            if V == 1:
                c = Subject_services()
                c.ajouter_matiere()
            elif V == 2:
                c = Subject_services()
                c.affecter_prof()
            elif V == 3:
                c = Subject_services()
                c.lister_matiere()
            elif V == 4:
                c = Subject_services()
                c.supprimer_matiere()
        elif W == 6:
            c = Statitics_services()
            c.best_students_()
    else:
        print(f"Rôle '{role}' non reconnu pour le moment.")
