# Données immuables dans une blockchain privée Ethereum

Enregistre dans la blockchain CPNV les métadonnées d'un PDF (chemin public +
hash SHA-256), puis permet de les relire (le mien + ceux des voisins) et de
vérifier l'intégrité d'un fichier.

## Installation

```
pip install -r requirements.txt
```

## Étapes

1. Créer le PDF :
   ```
   python creer_pdf.py
   ```
   → génère `samuel_theytaz.pdf` ("Hello from Samuel Theytaz to blockchain").

2. Publier le PDF sur GitHub (dossier public) et mettre son URL réelle dans
   `CHEMIN_PDF`, en haut de `metadata_blockchain.py`.

3. Configurer l'accès (comme l'exercice fil rouge) :
   ```
   cp .env.example .env     # puis remplir les 3 valeurs
   set -a && source .env && set +a
   ```

4. Lancer le programme :
   ```
   python metadata_blockchain.py
   ```
   - `[1]` écrit le PDF (chemin + hash) dans la blockchain
   - `[2]` affiche tous les PDF enregistrés (le mien + ceux des voisins)
   - `[3]` vérifie un PDF local (recalcule le hash et cherche la correspondance)

Le hash et le chemin sont stockés en JSON dans le champ `data` d'une
transaction envoyée à l'adresse nulle `0x0000…0000`. Une fois dans un bloc,
ces données ne peuvent plus être modifiées : elles sont immuables.
