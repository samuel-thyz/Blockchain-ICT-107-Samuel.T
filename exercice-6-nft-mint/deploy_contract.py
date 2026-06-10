"""
Deploie mon contrat NFT sur la blockchain (CPNV ou Ganache).

Le script lit l'ABI et le bytecode generes a la compilation
(TheytazSamuelNFT.abi et TheytazSamuelNFT.bin), deploie le contrat,
puis affiche son adresse.

Infos sensibles lues via os.environ (rien de sensible dans le code).

Samuel Theytaz - Module Blockchain
"""

from web3 import Web3
from web3.middleware import ExtraDataToPOAMiddleware
import os
import json

NOM_CONTRAT = "TheytazSamuelNFT"

RPC_URL = os.environ.get("RPC_URL")
SENDER_ADDRESS = os.environ.get("SENDER_ADDRESS")
PRIVATE_KEY = os.environ.get("PRIVATE_KEY")

if not RPC_URL or not SENDER_ADDRESS or not PRIVATE_KEY:
    print("Configuration manquante : definis RPC_URL, SENDER_ADDRESS et PRIVATE_KEY.")
    exit()

w3 = Web3(Web3.HTTPProvider(RPC_URL))
# La blockchain CPNV est en PoA : ce middleware permet de lire les blocs.
w3.middleware_onion.inject(ExtraDataToPOAMiddleware, layer=0)

if w3.is_connected():
    print("Connecté à la blockchain")
else:
    print("Connexion échouée")
    exit()

SENDER_ADDRESS = Web3.to_checksum_address(SENDER_ADDRESS)

# Fichiers generes a la compilation (Remix ou solc)
with open(f"{NOM_CONTRAT}.abi", "r") as f:
    abi = json.load(f)

with open(f"{NOM_CONTRAT}.bin", "r") as f:
    bytecode = f.read().strip()

contrat = w3.eth.contract(abi=abi, bytecode=bytecode)

# Transaction de deploiement
transaction = contrat.constructor().build_transaction({
    "from": SENDER_ADDRESS,
    "nonce": w3.eth.get_transaction_count(SENDER_ADDRESS),
    "gas": 3000000,
    "gasPrice": w3.eth.gas_price,
    "chainId": w3.eth.chain_id,
})

signed_tx = w3.eth.account.sign_transaction(transaction, PRIVATE_KEY)
tx_hash = w3.eth.send_raw_transaction(signed_tx.raw_transaction)

print("Déploiement en cours... hash :", tx_hash.hex())
recu = w3.eth.wait_for_transaction_receipt(tx_hash)

print("Contrat déployé !")
print("Adresse du contrat :", recu.contractAddress)

