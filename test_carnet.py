import unittest
from simulateur import CarnetOrdres

class TestCarnetOrdres(unittest.TestCase):
    
    def setUp(self):
        # Cette méthode se lance avant chaque test pour avoir un carnet vide
        self.carnet = CarnetOrdres()

    def test_ajout_achat_tri(self):
        # Test si les achats sont bien triés du plus grand au plus petit
        self.carnet.ajouter_ordre("achat", 10, 100)
        self.carnet.ajouter_ordre("achat", 10, 105) # Meilleur prix
        self.carnet.ajouter_ordre("achat", 10, 95)
        
        self.assertEqual(self.carnet.achats[0].prix, 105)
        self.assertEqual(self.carnet.achats[1].prix, 100)
        self.assertEqual(self.carnet.achats[2].prix, 95)

    def test_ajout_vente_tri(self):
        # Test si les ventes sont triées du plus petit au plus grand
        self.carnet.ajouter_ordre("vente", 10, 100)
        self.carnet.ajouter_ordre("vente", 10, 90) # Meilleur prix (moins cher)
        
        self.assertEqual(self.carnet.ventes[0].prix, 90)
        self.assertEqual(self.carnet.ventes[1].prix, 100)

    def test_pas_de_croisement(self):
        # Achat à 100, Vente à 101 -> Pas de match
        self.carnet.ajouter_ordre("achat", 10, 100)
        self.carnet.ajouter_ordre("vente", 10, 101)
        
        self.assertEqual(len(self.carnet.achats), 1)
        self.assertEqual(len(self.carnet.ventes), 1)
        self.assertEqual(len(self.carnet.transactions), 0)

    def test_croisement_total(self):
        # Achat 100, Vente 100 -> Match parfait
        self.carnet.ajouter_ordre("achat", 10, 100)
        self.carnet.ajouter_ordre("vente", 10, 100)
        
        # Les listes doivent être vides
        self.assertEqual(len(self.carnet.achats), 0)
        self.assertEqual(len(self.carnet.ventes), 0)
        # Il doit y avoir une transaction
        self.assertEqual(len(self.carnet.transactions), 1)
        self.assertEqual(self.carnet.transactions[0]["prix"], 100)

    def test_croisement_partiel(self):
        # Achat de 10, Vente de 4 -> Il doit rester un achat de 6
        self.carnet.ajouter_ordre("achat", 10, 100)
        self.carnet.ajouter_ordre("vente", 4, 100)
        
        self.assertEqual(len(self.carnet.ventes), 0) # Vente consommée
        self.assertEqual(len(self.carnet.achats), 1) # Achat reste
        self.assertEqual(self.carnet.achats[0].quantite, 6) # 10 - 4 = 6
        
        self.assertEqual(len(self.carnet.transactions), 1)
        self.assertEqual(self.carnet.transactions[0]["quantite"], 4)

    def test_prix_execution(self):
        # Scénario : Vente existante à 100. Achat arrive à 105.
        # Le prix d'exécution doit être 100 (avantage au premier arrivé)
        self.carnet.ajouter_ordre("vente", 10, 100)
        self.carnet.ajouter_ordre("achat", 10, 105)
        
        self.assertEqual(self.carnet.transactions[0]["prix"], 100)

if __name__ == '__main__':
    unittest.main()