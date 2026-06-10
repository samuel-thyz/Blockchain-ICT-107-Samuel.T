// SPDX-License-Identifier: MIT
pragma solidity ^0.8.24;

import "@openzeppelin/contracts/token/ERC721/extensions/ERC721URIStorage.sol";
import "@openzeppelin/contracts/access/Ownable.sol";

// Contrat NFT personnalise.
// Chaque mint cree un NFT qui pointe vers une image (son URL), en echange
// d'un paiement de 0.05 ETH.
contract TheytazSamuelNFT is ERC721URIStorage, Ownable {

    uint256 public prochainId;                  // id du prochain NFT a creer
    uint256 public constant PRIX = 0.05 ether;  // prix d'un mint

    constructor() ERC721("Theytaz Samuel NFT", "TSN") Ownable(msg.sender) {}

    // Cree un NFT pointant vers l'image donnee. Il faut envoyer au moins 0.05 ETH.
    function mint(string memory imageURI) public payable returns (uint256) {
        require(msg.value >= PRIX, "Il faut envoyer au moins 0.05 ETH");

        uint256 tokenId = prochainId;
        _safeMint(msg.sender, tokenId);
        _setTokenURI(tokenId, imageURI);

        prochainId += 1;
        return tokenId;
    }

    // Le proprietaire du contrat peut recuperer les ETH recus par les mints.
    function retirer() public onlyOwner {
        payable(owner()).transfer(address(this).balance);
    }
}
