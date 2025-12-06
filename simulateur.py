import time
import datetime

# Compteur global pour donner un ID unique à chaque ordre (plus simple pour suivre)
compteur_id = 1

class Ordre:
    def __init__(self, type_ordre, quantite, prix):
        global compteur_id
        self.id = compteur_id
        compteur_id += 1
        
        self.type_ordre = type_ordre
        self.quantite = float(quantite)
        self.prix = float(prix)
        self.timestamp = time.time() 

    def __repr__(self):
        # Affichage : ID - TYPE - QTE - PRIX
        return f"#{self.id} [{self.type_ordre.upper()}] {self.quantite} @ {self.prix} €"

class CarnetOrdres:
    def __init__(self):
        self.achats = [] 
        self.ventes = []
        self.transactions = []

    def ajouter_ordre(self, type_ordre, quantite, prix):
        nouveau = Ordre(type_ordre, quantite, prix)
        
        if type_ordre == "achat":
            self.achats.append(nouveau)
            # On trie pour avoir l'offre la plus haute en premier (reverse=True)
            self.achats.sort(key=lambda x: x.prix, reverse=True)
        else:
            self.ventes.append(nouveau)
            # On trie pour avoir le prix le plus bas en premier
            self.ventes.sort(key=lambda x: x.prix, reverse=False)

        print(f"-> Ordre ajouté : {nouveau}")
        
        # Vérification immédiate si une transaction est possible
        self.verifier_match()

    def verifier_match(self):
        # Tant qu'il y a des ordres des deux côtés et que les prix collent
        while (len(self.achats) > 0 and len(self.ventes) > 0):
            
            meilleur_achat = self.achats[0]
            meilleure_vente = self.ventes[0]

            # Si le prix d'achat est plus bas que le prix de vente, on ne peut pas faire affaire
            if meilleur_achat.prix < meilleure_vente.prix:
                break 

            # Sinon, il y a match !
            # On prend la quantité max possible (le plus petit des deux ordres)
            qte_echange = min(meilleur_achat.quantite, meilleure_vente.quantite)
            
            # Le prix est fixé par l'ordre qui était là en premier (règle simplifiée)
            if meilleure_vente.timestamp < meilleur_achat.timestamp:
                prix_exec = meilleure_vente.prix
            else:
                prix_exec = meilleur_achat.prix
            
            # Enregistrement transaction
            self.transactions.append({
                "id_achat": meilleur_achat.id,
                "id_vente": meilleure_vente.id,
                "prix": prix_exec,
                "quantite": qte_echange,
                "time": datetime.datetime.now().strftime("%H:%M:%S")
            })

            print(f"*** TRANSACTION : {qte_echange} unités échangées à {prix_exec} € ***")

            # Mise à jour des quantités restantes
            meilleur_achat.quantite -= qte_echange
            meilleure_vente.quantite -= qte_echange
            
            # Arrondi pour éviter les bugs style 0.000000001
            meilleur_achat.quantite = round(meilleur_achat.quantite, 2)
            meilleure_vente.quantite = round(meilleure_vente.quantite, 2)

            # Si un ordre est vide (quantité = 0), on le supprime de la liste
            if meilleur_achat.quantite == 0:
                self.achats.pop(0)
            if meilleure_vente.quantite == 0:
                self.ventes.pop(0)

    def afficher_carnet(self):
        print("\n=== CARNET D'ORDRES ===")
        print("--- VENTES (Asks) ---")
        # Affichage inversé pour voir les prix "monter"
        for v in reversed(self.ventes): 
            print(f"  {v.prix} €  |  Qté: {v.quantite}  (Id: {v.id})")
        
        print("---------------------")
        print("--- ACHATS (Bids) ---")
        for a in self.achats:
            print(f"  {a.prix} €  |  Qté: {a.quantite}  (Id: {a.id})")
        print("=======================\n")

# Main
if __name__ == "__main__":
    carnet = CarnetOrdres()
    print("Simulateur Bourse (Order Book) - Version Portfolio")
    print("Commandes : 'achat QTE PRIX', 'vente QTE PRIX', 'afficher', 'historique', 'quitter'")
    
    while True:
        try:
            entree = input("Action > ").strip().lower()

            if entree == "quitter":
                print("Arrêt du programme.")
                # TODO: Sauvegarder l'historique dans un fichier CSV avant de quitter
                break

            elif entree == "afficher":
                carnet.afficher_carnet()

            elif entree == "historique":
                print("\nHistorique des trades :")
                if not carnet.transactions:
                    print("  Aucune transaction pour le moment.")
                for t in carnet.transactions:
                    print(f"  [{t['time']}] {t['quantite']} @ {t['prix']} € (Ach #{t['id_achat']} / Vte #{t['id_vente']})")
                print("")

            elif entree.startswith("achat") or entree.startswith("vente"):
                mots = entree.split()
                if len(mots) != 3:
                    print("Erreur de syntaxe. Exemple : achat 10 100")
                    continue
                
                type_o = mots[0]
                qte = float(mots[1])
                prix = float(mots[2])

                carnet.ajouter_ordre(type_o, qte, prix)

            else:
                print("Commande pas comprise. Réessayez.")
        
        except ValueError:
            print("Erreur : Il faut entrer des nombres pour la quantité et le prix.")
        except Exception as e:
            print(f"Bug imprévu : {e}")