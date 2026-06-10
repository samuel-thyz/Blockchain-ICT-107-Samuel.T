"""
Exercice fil rouge - Envoi de 0.1 ETH a toute la classe.

Le script se connecte a la blockchain privee du CPNV, affiche le solde de
chaque camarade (adresses lues dans adresses.txt), puis envoie 0.1 ETH a
chacun en signant les transactions avec ma cle privee.

Securisation des infos sensibles (objectif de l'exercice) : l'URL du noeud,
mon adresse et ma cle privee ne sont PAS ecrites en dur dans le code. Elles
sont lues dans des variables d'environnement (os.environ), donc rien de
sensible ne se retrouve sur Git.

Samuel Theytaz - Module Blockchain
"""

from web3 import Web3
import os


# ==========================================================
# CONFIGURATION
# ==========================================================

# Infos sensibles lues depuis l'environnement, pas ecrites dans le code.
RPC_URL = os.environ.get("RPC_URL")
SENDER_ADDRESS = os.environ.get("SENDER_ADDRESS")
PRIVATE_KEY = os.environ.get("PRIVATE_KEY")

# Montant a envoyer a chaque adresse (en ETH)
AMOUNT_TO_SEND = 0.1

if not RPC_URL or not SENDER_ADDRESS or not PRIVATE_KEY:
    print("Configuration manquante : definis RPC_URL, SENDER_ADDRESS et PRIVATE_KEY.")
    exit()


# ==========================================================
# CONNEXION A LA BLOCKCHAIN
# ==========================================================

w3 = Web3(Web3.HTTPProvider(RPC_URL))

if w3.is_connected():
    print("Connecté à la blockchain")
else:
    print("Connexion échouée")
    exit()

SENDER_ADDRESS = Web3.to_checksum_address(SENDER_ADDRESS)


# ==========================================================
# LECTURE DES ADRESSES
# ==========================================================
def lire_adresses(fichier):
    """
    Lire les adresses Ethereum depuis un fichier texte.
    Retourne une liste d'adresses valides.
    """
    adresses = []

    with open(fichier, "r") as f:
        for ligne in f:
            adresse = ligne.strip()

            # Vérifier que l'adresse est valide (ignore lignes vides et commentaires)
            if Web3.is_address(adresse):
                adresses.append(Web3.to_checksum_address(adresse))

    return adresses


# ==========================================================
# AFFICHER LES SOLDES
# ==========================================================
def afficher_soldes(adresses):
    """
    Affiche le solde de chaque adresse.
    """

    for adresse in adresses:
        balance_wei = w3.eth.get_balance(adresse)
        balance_eth = w3.from_wei(balance_wei, "ether")

        print(f"{adresse} : {balance_eth} ETH")


# ==========================================================
# ENVOI DE TRANSACTION
# ==========================================================
def envoyer_eth(destinataire, montant_eth, nonce):
    """
    Construit, signe et envoie une transaction.
    """

    transaction = {
        "nonce": nonce,
        "to": destinataire,
        "value": w3.to_wei(montant_eth, "ether"),
        "gas": 21000,
        "gasPrice": w3.eth.gas_price,
        "chainId": w3.eth.chain_id
    }

    # Signature de la transaction avec la cle privee
    signed_tx = w3.eth.account.sign_transaction(transaction, PRIVATE_KEY)

    # Envoi sur le reseau
    tx_hash = w3.eth.send_raw_transaction(signed_tx.raw_transaction)

    return tx_hash.hex()


# ==========================================================
# PROGRAMME PRINCIPAL
# ==========================================================
def main():
    adresses = lire_adresses("adresses.txt")

    print("\n=== Soldes avant envoi ===")
    afficher_soldes(adresses)

    # Récupération du nonce initial (numéro de la prochaine transaction du compte)
    nonce = w3.eth.get_transaction_count(SENDER_ADDRESS)

    print("\n=== Envoi des transactions ===")

    for adresse in adresses:
        try:
            tx_hash = envoyer_eth(
                adresse,
                AMOUNT_TO_SEND,
                nonce
            )

            print(f"Transaction envoyée vers {adresse}")
            print(f"Hash : {tx_hash}")

            # Incrément du nonce pour la transaction suivante
            nonce += 1

        except Exception as e:
            print(f"Erreur : {e}")

    print("\n=== Soldes après envoi ===")
    afficher_soldes(adresses)


if __name__ == "__main__":
    main()
