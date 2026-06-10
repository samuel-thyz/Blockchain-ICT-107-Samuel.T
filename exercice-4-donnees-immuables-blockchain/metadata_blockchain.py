"""
Exercice - Ecrire des donnees immuables dans une blockchain privee Ethereum.

Le script enregistre dans la blockchain CPNV les metadonnees de mon PDF
(le chemin public + le hash SHA-256), sous forme d'une transaction envoyee
a l'adresse nulle. Il sait aussi relire ces metadonnees (les miennes et
celles des voisins) et verifier qu'un PDF correspond bien a un hash enregistre.

Les infos sensibles sont lues via os.environ (rien de sensible dans le code).

Samuel Theytaz - Module Blockchain
"""

from web3 import Web3
from web3.middleware import ExtraDataToPOAMiddleware
import os
import json
import hashlib


# ==========================================================
# CONFIGURATION
# ==========================================================

# Adresse nulle : sert a ecrire des donnees sans transferer d'ETH.
NULL_ADDRESS = "0x0000000000000000000000000000000000000000"

# Mon PDF : le fichier local a hasher et l'URL publique ou il est publie.
FICHIER_PDF = "samuel_theytaz.pdf"
CHEMIN_PDF = "https://github.com/samuel-thyz/Blockchain-ICT-107-Samuel.T/blob/main/exercice-4-donnees-immuables-blockchain/samuel_theytaz.pdf"

# Infos sensibles lues depuis l'environnement.
RPC_URL = os.environ.get("RPC_URL")
SENDER_ADDRESS = os.environ.get("SENDER_ADDRESS")
PRIVATE_KEY = os.environ.get("PRIVATE_KEY")

if not RPC_URL or not SENDER_ADDRESS or not PRIVATE_KEY:
    print("Configuration manquante : definis RPC_URL, SENDER_ADDRESS et PRIVATE_KEY.")
    exit()


# ==========================================================
# CONNEXION A LA BLOCKCHAIN
# ==========================================================

w3 = Web3(Web3.HTTPProvider(RPC_URL))
# La blockchain CPNV est en PoA : ce middleware permet de lire les blocs.
w3.middleware_onion.inject(ExtraDataToPOAMiddleware, layer=0)

if w3.is_connected():
    print("Connecté à la blockchain")
else:
    print("Connexion échouée")
    exit()

SENDER_ADDRESS = Web3.to_checksum_address(SENDER_ADDRESS)


# ==========================================================
# HASH
# ==========================================================
def hacher_fichier(chemin):
    """Calcule le SHA-256 d'un fichier (même logique que l'exercice de hash)."""
    with open(chemin, "rb") as f:
        contenu = f.read()
    return hashlib.sha256(contenu).hexdigest()


# ==========================================================
# ECRITURE DANS LA BLOCKCHAIN
# ==========================================================
def ecrire_dans_blockchain():
    """Enregistre le chemin et le hash de mon PDF dans la blockchain."""
    hash_pdf = hacher_fichier(FICHIER_PDF)

    # Les metadonnees sont mises en JSON, puis converties en hexadecimal
    # pour etre placees dans le champ "data" de la transaction.
    metadonnees = {"chemin": CHEMIN_PDF, "hash": hash_pdf}
    data_hex = w3.to_hex(text=json.dumps(metadonnees))

    transaction = {
        "nonce": w3.eth.get_transaction_count(SENDER_ADDRESS),
        "to": NULL_ADDRESS,            # adresse nulle : on ecrit, on ne transfere pas
        "value": 0,                    # aucun ETH envoye
        "gas": 200000,                 # plus eleve qu'un transfert simple (il y a des donnees)
        "gasPrice": w3.eth.gas_price,
        "chainId": w3.eth.chain_id,
        "data": data_hex,
    }

    signed_tx = w3.eth.account.sign_transaction(transaction, PRIVATE_KEY)
    tx_hash = w3.eth.send_raw_transaction(signed_tx.raw_transaction)

    print("Métadonnées envoyées dans la blockchain.")
    print("Hash de la transaction :", tx_hash.hex())


# ==========================================================
# LECTURE DEPUIS LA BLOCKCHAIN
# ==========================================================
def lire_metadonnees():
    """
    Parcourt tous les blocs et retourne les metadonnees de chaque PDF
    enregistre (transactions envoyees a l'adresse nulle).
    """
    resultats = []
    dernier_bloc = w3.eth.block_number

    for numero in range(dernier_bloc + 1):
        bloc = w3.eth.get_block(numero, full_transactions=True)

        for tx in bloc.transactions:
            if tx["to"] == NULL_ADDRESS and tx["input"]:
                try:
                    infos = json.loads(w3.to_text(tx["input"]))
                    resultats.append(infos)
                except Exception:
                    # Donnees qui ne sont pas notre JSON : on les ignore.
                    continue

    return resultats


def afficher_metadonnees():
    """Affiche les métadonnées de tous les PDF (le mien + ceux des voisins)."""
    print("\nLecture de la blockchain en cours...")
    entrees = lire_metadonnees()

    if not entrees:
        print("Aucune métadonnée trouvée.")
        return

    print(f"{len(entrees)} entrée(s) trouvée(s) :")
    for infos in entrees:
        if "chemin" in infos and "hash" in infos:
            print("-", infos["chemin"])
            print("  hash :", infos["hash"])
        else:
            print("- (autre format) :", infos)


# ==========================================================
# VERIFICATION
# ==========================================================
def verifier_pdf():
    """
    Recalcule le hash d'un PDF local et cherche une correspondance parmi
    les hash enregistres dans la blockchain.
    """
    chemin = input("Chemin du PDF à vérifier : ").strip()

    if not os.path.isfile(chemin):
        print("Fichier introuvable.")
        return

    hash_local = hacher_fichier(chemin)
    print("Hash du fichier :", hash_local)

    print("Recherche dans la blockchain...")
    for infos in lire_metadonnees():
        if infos.get("hash") == hash_local:
            print("Correspondance trouvée : ce PDF est bien celui enregistré.")
            print("Chemin enregistré :", infos.get("chemin"))
            return

    print("Aucune correspondance : ce fichier ne figure pas dans la blockchain.")


# ==========================================================
# PROGRAMME PRINCIPAL
# ==========================================================
def main():
    while True:
        print("\n=== Données immuables dans la blockchain ===")
        print("[1] Écrire mon PDF (chemin + hash)")
        print("[2] Afficher les PDF enregistrés (le mien + ceux des voisins)")
        print("[3] Vérifier un PDF local")
        print("[4] Quitter")
        choix = input("Votre choix : ").strip()

        if choix == "1":
            ecrire_dans_blockchain()
        elif choix == "2":
            afficher_metadonnees()
        elif choix == "3":
            verifier_pdf()
        elif choix == "4":
            break
        else:
            print("Choix invalide.")


if __name__ == "__main__":
    main()
