import sqlite3
import pathlib
from utils.logger import logging

# Chemin vers la base de données (dossier frère 'database')
chemin_base = pathlib.Path(__file__).parent.parent / 'database' / 'datase.db'

class Utilisateur_models:

    def ajouter_user(self,name,role,mot_de_passe,email):
        try:
            conn=sqlite3.connect(chemin_base)
            c= conn.cursor()
            requete=('INSERT INTO users (name,role,mot_de_passe,email) VALUES(?, ?, ?,?)') 
            values=(name,role,mot_de_passe,email)
            c.execute(requete,values)
            last_id=c.lastrowid
            conn.commit()
            conn.close()
            return last_id # retourner l'id de l'user
        except ValueError:
            logging.error('echec')
            print(' echec')
        
        
    def afficher_user(self):
        conn = sqlite3.connect(chemin_base)
        cursor = conn.cursor()
        cursor.execute("""SELECT * FROM users """)
        reslt=cursor.fetchall()
        conn.close()
        return reslt

        

    def modifier_user(self,W):
        
     
            
            
            if W==1 :
                new_name= input("quel est le nouveau nom? :")
                votre_id=int(input("l'id_users?: "))
                try:
                    conn=sqlite3.connect(chemin_base)
                    c= conn.cursor()
                    requete=("UPDATE users SET name =?  WHERE id_users= ? ")
                    valeurs=(new_name,votre_id)
                    c.execute(requete,valeurs)
                    print('modification faite my G!!')
                    conn.commit()
                    conn.close() 
                except ValueError:
                    print(" AHHH POTO !!")      
                
                
            elif W==2:    
                new_prenom= input("quel est le nouveau role? :")
                votre_id=int(input("l'id_users?:  "))
                try:
                      conn=sqlite3.connect(chemin_base)
                      c= conn.cursor()
                      requete=("UPDATE users SET role =?  WHERE id_users= ? ")
                      valeurs=(new_prenom,votre_id)
                      c.execute(requete,valeurs)
                      conn.commit()
                      conn.close()
                      print('modification faite my G!!')
                except ValueError:
                         print(" AHHH POTO !!")   

              
            elif W==3:
                new_classe= input("quel est le nouveau mode de passe? :")
                votre_id=int(input("l'id_users?: "))
                try:
                    conn=sqlite3.connect(chemin_base)
                    c= conn.cursor()
                    requete=("UPDATE users SET mot_de_passe=?  WHERE id_users= ? ")
                    valeurs=(new_classe,votre_id)
                    c.execute(requete,valeurs)
                    conn.commit()
                    conn.close()
                    print('modification faite my G!!')
                except ValueError:
                    print(" AHHH POTO !!")  
                
            elif W==4:
                new_age= input("quel est le nouvelle email? :")
                votre_id=int(input("l'id users?"))
                try:
                    conn=sqlite3.connect(chemin_base)
                    c= conn.cursor()
                    requete=("UPDATE users SET email =?  WHERE id_users= ? ")
                    valeurs=(new_age,votre_id)
                    c.execute(requete,valeurs)
                    conn.commit()
                    conn.close ()
                    print('modification faite my G!!')
                except ValueError:
                    print(" AHHH POTO !!")
               
            elif W==5:  
                new_matricule= input("quel est le nouveau matricule? :")
                votre_id=int(input("l'id users?"))
                conn=sqlite3.connect(chemin_base)
                try :   
                    c= conn.cursor()
                    requete=("UPDATE users SET matricule =?  WHERE id_users= ? ")
                    valeurs=(new_matricule,votre_id)
                    c.execute(requete,valeurs)
                    conn.commit()
                    conn.close ()
                    print('modification faite my G!!')
                except ValueError:
                    print(" AHHH POTO !!")
            else :
                print(" choix non valide")  
                
                   
    
    
    def supprimer_user(self,W):
    
                try:
         
                 conn=sqlite3.connect(chemin_base)
                 c=conn.cursor()
                 requete= ('DELETE FROM users where id_users=?')
                 valeurs=(W,)
                 c.execute(requete,valeurs)
                 conn.commit()
                 conn.close()
                 print('suppression réussis')

                except ValueError:
                   print("suppression échouer")    

    def verifier_connexion(self, email, motpass):
        """Exécute la requête SQL brute et retourne le rôle ou None."""
        
        conn = sqlite3.connect(chemin_base)
        cursor = conn.cursor()
        requete="SELECT * FROM users WHERE  mot_de_passe= ? AND email=?"
        values=(motpass,email)
        cursor.execute(requete,values)

        
        resultat = cursor.fetchone()
    
        conn.close()
        return resultat
        
        # cursor.fetchone() retourne un tuple comme ('etudiant',) ou None
        









