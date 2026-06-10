# Transaction Ethereum avec MetaMask — analyse des frais

But : envoyer des ETH à un camarade avec MetaMask, comparer les soldes
avant/après, et comprendre pourquoi il « manque » un peu d'ETH au total.

- Réseau : Ethereum CPNV
- Outil : MetaMask (envoi manuel)
- Montant envoyé : 0,1 ETH
- Destinataire : un camarade (0x9b0e…36896)

## Tableau des montants

| Élément | Montant (ETH) |
|---|---|
| Mon solde avant la transaction | 9 |
| Mon solde après la transaction | 8,9 (précisément 8,89999998) |
| Solde reçu par mon camarade | 0,1 |
| Montant « manquant » (frais de gas) | 0,00000002 |

Au total, 0,10000002 ETH ont quitté mon compte : les 0,1 ETH envoyés + 0,00000002 ETH de frais.

## Réflexion

**Mon camarade a-t-il bien reçu le montant envoyé ?**
Oui, il a reçu exactement 0,1 ETH, soit le montant que j'ai indiqué dans MetaMask.

**Mon solde a-t-il baissé de plus que le montant envoyé ?**
Oui, un tout petit peu plus : mon compte a perdu 0,10000002 ETH, donc les 0,1 ETH envoyés plus 0,00000002 ETH en supplément.

**Où est passée la différence ?**
Elle n'est pas allée chez mon camarade. Elle a été prélevée en plus, au moment de valider la transaction sur le réseau.

**Pourquoi cette « perte » existe-t-elle ?**
Parce qu'une transaction doit être vérifiée et inscrite dans un bloc. Ce traitement a un coût, et ça évite aussi que le réseau soit noyé sous des transactions inutiles (spam).

**À qui va cette différence et pour quoi faire ?**
Elle va au validateur qui ajoute la transaction à la blockchain. C'est sa récompense pour le travail de validation : ça le motive à faire tourner le réseau et ça garde le système sécurisé.

**Comment s'appelle cette différence ?**
Ce sont les frais de transaction. Sur Ethereum, on parle de « gas » (frais de gaz).

## Conclusion

Le destinataire reçoit toujours pile le montant indiqué. C'est l'expéditeur qui paie en plus les frais de gas. La différence entre ce qui quitte mon compte et ce qui arrive chez le camarade, ce sont donc ces frais, qui rémunèrent le réseau.

Ici les frais sont minuscules (0,00000002 ETH, environ 20 Gwei) parce que c'est un réseau de test, mais le principe est exactement le même que sur le vrai réseau Ethereum, où ils peuvent être bien plus élevés.
