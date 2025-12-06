# Simulateur de Carnet d'Ordres Boursier (Order Book) 📈

Petit projet Python réalisé en 2 jours pour montrer mes compétences en POO et en algorithmique, dans le cadre de mon portfolio pour ma recherche d'alternance.

C'est une implémentation simplifiée d'un moteur de matching qui gère des ordres d'achat et de vente et exécute les transactions quand les prix correspondent.

## Fonctionnalités

- **Carnet d'ordres** : Gestion de deux listes (Achats et Ventes).
- **Algorithme de tri** : 
  - Les achats (Bids) sont triés par prix décroissant (meilleure offre en haut).
  - Les ventes (Asks) sont triées par prix croissant (meilleur prix en haut).
- **Matching Engine** : Exécution automatique des transactions quand `Prix Achat >= Prix Vente`.
- **Gestion des quantités** : Supporte les exécutions partielles (ex: un ordre de 100 unités remplit partiellement un ordre de 30 unités).
- **Historique** : Enregistrement des trades effectués.

## Comment lancer le projet

Il n'y a aucune dépendance lourde à installer, c'est du Python en vanilla.

1. Cloner le repo :
   ```bash
   git clone https://github.com/ton-pseudo/order-book-simulator.git