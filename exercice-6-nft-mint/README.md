# NFT — compilation, déploiement et mint (TheytazSamuelNFT)

Contrat ERC721 : chaque `mint()` crée un NFT pointant vers une image (URL),
en échange de 0.05 ETH. Cycle complet : compilation → déploiement → mint → vérification.

## 1. Installation

```
pip install -r requirements.txt
```

## 2. Compiler le contrat → générer .abi et .bin

**Avec Remix (le plus simple) :**
1. Ouvrir https://remix.ethereum.org
2. Créer `TheytazSamuelNFT.sol` et y coller le contenu du fichier `.sol`.
3. Onglet *Solidity compiler* → version **0.8.24 ou plus** → **Compile**
   (Remix télécharge OpenZeppelin tout seul).
4. Récupérer les deux artefacts et les enregistrer **à côté des scripts** :
   - l'ABI → fichier `TheytazSamuelNFT.abi`
   - le bytecode (champ *object*) → fichier `TheytazSamuelNFT.bin`

**Avec solc en ligne de commande (alternative, nécessite OpenZeppelin via npm) :**
```
npm install @openzeppelin/contracts
solc @openzeppelin/=node_modules/@openzeppelin/ --abi --bin TheytazSamuelNFT.sol -o build --overwrite
```
puis renommer les fichiers obtenus en `TheytazSamuelNFT.abi` et `TheytazSamuelNFT.bin`.

## 3. Configurer l'accès

```
cp .env.example .env        # remplir RPC_URL, SENDER_ADDRESS, PRIVATE_KEY
set -a && source .env && set +a
```

## 4. Déployer

```
python deploy_contract.py
```
→ Noter l'adresse affichée et l'envoyer au formateur sur Teams (prénom, nom, groupe).

## 5. Minter deux images

1. Héberger deux images (Imgur, IPFS…) et mettre leurs URLs dans `IMAGES` (`mint_nft.py`).
2. Ajouter l'adresse du contrat dans `.env` :
   ```
   CONTRACT_ADDRESS=0x...
   set -a && source .env && set +a
   ```
3. Lancer :
   ```
   python mint_nft.py
   ```
   → 2 NFT mintés (0.05 ETH chacun). Vérifier dans MetaMask ou l'explorateur de blocs.

## 6. (Optionnel) Transfert

Depuis MetaMask, transférer un NFT à un camarade et lui demander de confirmer la réception.

---
Note : contrat écrit pour OpenZeppelin v5 (constructeur `Ownable(msg.sender)`, `ERC721URIStorage`).
