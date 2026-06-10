"""
Appelle la fonction mint() de mon contrat NFT deja deploye.

Le script minte deux images (deux URLs), en envoyant 0.05 ETH a chaque appel.

Infos sensibles lues via os.environ. L'adresse du contrat (renvoyee par
deploy_contract.py) est lue dans CONTRACT_ADDRESS.

Samuel Theytaz - Module Blockchain
"""

from web3 import Web3
from web3.middleware import ExtraDataToPOAMiddleware
import os
import json

NOM_CONTRAT = "TheytazSamuelNFT"

# Les deux images a minter (URLs raw GitHub : le repo doit etre PUBLIC pour qu'elles s'affichent)
IMAGES = [
    "https://raw.githubusercontent.com/samuel-thyz/Blockchain-ICT-107-Samuel.T/main/Images/Meme-Chill-Guy-1982528.jpg",
    "https://raw.githubusercontent.com/samuel-thyz/Blockchain-ICT-107-Samuel.T/main/Images/inner-peace-v0-s4nzjx2ov8nf1.jpeg.webp",
]

RPC_URL = os.environ.get("RPC_URL")
SENDER_ADDRESS = os.environ.get("SENDER_ADDRESS")
PRIVATE_KEY = os.environ.get("PRIVATE_KEY")
CONTRACT_ADDRESS = os.environ.get("CONTRACT_ADDRESS")

if not RPC_URL or not SENDER_ADDRESS or not PRIVATE_KEY or not CONTRACT_ADDRESS:
    print("Configuration manquante : definis RPC_URL, SENDER_ADDRESS, PRIVATE_KEY et CONTRACT_ADDRESS.")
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
CONTRACT_ADDRESS = Web3.to_checksum_address(CONTRACT_ADDRESS)

with open(f"{NOM_CONTRAT}.abi", "r") as f:
    abi = json.load(f)

contrat = w3.eth.contract(address=CONTRACT_ADDRESS, abi=abi)

nonce = w3.eth.get_transaction_count(SENDER_ADDRESS)

for image in IMAGES:
    transaction = contrat.functions.mint(image).build_transaction({
        "from": SENDER_ADDRESS,
        "value": w3.to_wei(0.05, "ether"),   # 0.05 ETH envoyes avec l'appel
        "nonce": nonce,
        "gas": 300000,
        "gasPrice": w3.eth.gas_price,
        "chainId": w3.eth.chain_id,
    })

    signed_tx = w3.eth.account.sign_transaction(transaction, PRIVATE_KEY)
    tx_hash = w3.eth.send_raw_transaction(signed_tx.raw_transaction)
    w3.eth.wait_for_transaction_receipt(tx_hash)

    print("NFT minté pour :", image)
    print("Hash :", tx_hash.hex())

    nonce += 1

print("Terminé : 2 NFT mintés.")
