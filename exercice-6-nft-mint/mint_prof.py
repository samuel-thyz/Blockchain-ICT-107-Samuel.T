"""
Envoyer au prof
Samuel Theytaz - Module Blockchain
"""

from web3 import Web3
from web3.middleware import ExtraDataToPOAMiddleware
import os

# Contrat NFT de l'enseignant (adresse fournie par lui)
CONTRAT_PROF = "0x9A8C8E2EB8F6fA1Bd7EF9161417F64E48bf54225"

# Image a minter
IMAGE = "https://raw.githubusercontent.com/samuel-thyz/Blockchain-ICT-107-Samuel.T/main/Images/Meme-Chill-Guy-1982528.jpg"

# ABI minimal : la fonction mint(string) payante
ABI = [{
    "inputs": [{"internalType": "string", "name": "uri", "type": "string"}],
    "name": "mint",
    "outputs": [],
    "stateMutability": "payable",
    "type": "function",
}]

RPC_URL = os.environ.get("RPC_URL")
SENDER_ADDRESS = os.environ.get("SENDER_ADDRESS")
PRIVATE_KEY = os.environ.get("PRIVATE_KEY")

w3 = Web3(Web3.HTTPProvider(RPC_URL))
w3.middleware_onion.inject(ExtraDataToPOAMiddleware, layer=0)

if not w3.is_connected():
    print("Connexion échouée")
    exit()

sender = Web3.to_checksum_address(SENDER_ADDRESS)
contrat = w3.eth.contract(address=Web3.to_checksum_address(CONTRAT_PROF), abi=ABI)

transaction = contrat.functions.mint(IMAGE).build_transaction({
    "from": sender,
    "value": w3.to_wei(0.05, "ether"),
    "nonce": w3.eth.get_transaction_count(sender),
    "gas": 300000,
    "gasPrice": w3.eth.gas_price,
    "chainId": w3.eth.chain_id,
})

signed = w3.eth.account.sign_transaction(transaction, PRIVATE_KEY)
tx_hash = w3.eth.send_raw_transaction(signed.raw_transaction)
recu = w3.eth.wait_for_transaction_receipt(tx_hash)

if recu.status == 1:
    print("NFT minté sur le contrat du prof ! Hash :", tx_hash.hex())
else:
    print("Échec (revert) : le contrat du prof attend peut-être un autre format de mint.")
    print("Hash :", tx_hash.hex())