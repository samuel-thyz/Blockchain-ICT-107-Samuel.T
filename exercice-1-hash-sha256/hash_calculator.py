"""
Exercice 1 - Calcul de hash SHA-256
-----------------------------------
Ce script calcule l'empreinte SHA-256 d'un texte saisi au clavier
ou d'un fichier existant sur le disque.

Auteur : Samuel Theytaz
Module : Blockchain
"""

import hashlib  # Bibliothèque standard pour les fonctions de hachage
import os       # Pour vérifier l'existence des fichiers


# Nom du fichier où l'on peut sauvegarder les résultats (le bonus)
FICHIER_SORTIE = "hash_output.txt"


def hacher_texte(texte):
    # On encode le texte en octets (UTF-8) puis on calcule le SHA-256.
    return hashlib.sha256(texte.encode("utf-8")).hexdigest()


def hacher_fichier(chemin):
    # Lecture en mode binaire ("rb"), par blocs de 4 Ko pour ne pas
    # tout charger en mémoire si le fichier est volumineux.
    hasher = hashlib.sha256()
    with open(chemin, "rb") as f:
        for bloc in iter(lambda: f.read(4096), b""):
            hasher.update(bloc)
    return hasher.hexdigest()


def sauvegarder_resultat(source, hash_obtenu):
    # Mode "a" (append) : on conserve l'historique des hash calculés.
    with open(FICHIER_SORTIE, "a", encoding="utf-8") as f:
        f.write(f"Source  : {source}\n")
        f.write(f"SHA-256 : {hash_obtenu}\n")
        f.write("-" * 60 + "\n")
    print(f"Résultat sauvegardé dans '{FICHIER_SORTIE}'.")


def proposer_sauvegarde(source, hash_obtenu):
    reponse = input("\nSauvegarder ce résultat ? (o/n) : ").strip().lower()
    if reponse in ("o", "oui"):
        sauvegarder_resultat(source, hash_obtenu)


def option_texte():
    texte = input("Entrez le texte à hacher : ")
    if texte == "":
        print("Erreur : le texte est vide.")
        return
    hash_obtenu = hacher_texte(texte)
    print(f"\nSHA-256 : {hash_obtenu}")
    proposer_sauvegarde(f'Texte : "{texte}"', hash_obtenu)


def option_fichier():
    chemin = input("Entrez le chemin du fichier : ").strip()
    if chemin == "":
        print("Erreur : aucun chemin saisi.")
        return
    if not os.path.isfile(chemin):
        print(f"Erreur : le fichier '{chemin}' est introuvable.")
        return
    try:
        hash_obtenu = hacher_fichier(chemin)
    except OSError as erreur:
        # Couvre les permissions refusées et autres erreurs de lecture.
        print(f"Erreur lors de la lecture du fichier : {erreur}")
        return
    print(f"\nSHA-256 : {hash_obtenu}")
    proposer_sauvegarde(f"Fichier : {chemin}", hash_obtenu)


def main():
    print("Bienvenue dans le calculateur de hash SHA-256 !")

    while True:
        print("\n" + "=" * 50)
        print("   Calculateur de hash SHA-256")
        print("=" * 50)
        print("[1] Hacher un texte")
        print("[2] Hacher un fichier")
        print("[3] Quitter")
        choix = input("\nVotre choix : ").strip()

        if choix == "1":
            option_texte()
        elif choix == "2":
            option_fichier()
        elif choix == "3":
            print("\nÀ bientôt !")
            break
        else:
            print("Choix invalide. Veuillez entrer 1, 2 ou 3.")


# main() ne se lance que si l'on exécute ce fichier directement.
if __name__ == "__main__":
    main()
