import string

# ----------------- Fonctions d'analyse -----------------

def compter_mots(texte):
    """Compte le nombre de mots dans le texte."""
    mots = texte.split()
    return len(mots)

def frequence_mots(texte):
    """Retourne un dictionnaire avec la fréquence de chaque mot."""
    dico = {}
    mots = texte.split()
    for mot in mots:
        mot = mot.strip(string.punctuation).lower()
        if mot != "":
            if mot in dico:
                dico[mot] += 1
            else:
                dico[mot] = 1
    return dico

def longueur_moyenne_mots(texte):
    """Calcule la longueur moyenne des mots."""
    mots = [mot.strip(string.punctuation) for mot in texte.split() if mot.strip(string.punctuation)]
    total = 0
    for mot in mots:
        total += len(mot)
    if len(mots) == 0:
        return 0
    return total / len(mots)

def trouver_palindromes(texte):
    """Trouve les mots qui sont des palindromes."""
    mots_uniques = set(mot.strip(string.punctuation).lower() for mot in texte.split())
    palindromes = []
    for mot in mots_uniques:
        if len(mot) > 1 and mot == mot[::-1]:
            palindromes.append(mot)
    return palindromes

def separer_phrases(texte):
    """Découpe le texte en phrases basées sur ., ?, !"""
    phrase = ""
    phrases = []
    for caractere in texte:
        phrase += caractere
        if caractere in ".!?":
            phrases.append(phrase.strip())
            phrase = ""
    if phrase:
        phrases.append(phrase.strip())
    return phrases

def longueur_phrases(texte):
    """Retourne une liste contenant la longueur de chaque phrase."""
    liste = separer_phrases(texte)
    longueurs = []
    for p in liste:
        mots = p.split()
        longueurs.append(len(mots))
    return longueurs

def compter_ponctuation(texte):
    """Compte les signes de ponctuation utilisés."""
    signes = {}
    for caractere in texte:
        if caractere in string.punctuation:
            if caractere in signes:
                signes[caractere] += 1
            else:
                signes[caractere] = 1
    return signes

def diversite_vocabulaire(texte):
    """Calcule le rapport entre mots uniques et nombre total de mots."""
    mots = [mot.strip(string.punctuation).lower() for mot in texte.split()]
    mots_uniques = set(mots)
    if len(mots) == 0:
        return 0
    return len(mots_uniques) / len(mots)

# ----------------- Rapport complet -----------------

def rapport(texte):
    print("=== ANALYSE DU TEXTE ===\n")

    # --- Analyse lexicale ---
    print("1. Analyse lexicale :")
    nb_mots = compter_mots(texte)
    print("Nombre total de mots :", nb_mots)

    freq = frequence_mots(texte)
    print("Fréquence des mots :", freq)

    longueur_moy = longueur_moyenne_mots(texte)
    print("Longueur moyenne des mots :", round(longueur_moy, 2))

    max_occ = max(freq.values())
    mots_plus = [mot for mot, occ in freq.items() if occ == max_occ]
    print("Mot(s) le(s) plus utilisé(s) :", mots_plus, "(", max_occ, "fois )")

    print("Palindromes :", trouver_palindromes(texte))
    print()

    # --- Analyse grammaticale ---
    print("2. Analyse grammaticale :")
    phrases = separer_phrases(texte)
    print("Nombre de phrases :", len(phrases))
    print("Longueurs des phrases :", longueur_phrases(texte))
    print("Ponctuation utilisée :", compter_ponctuation(texte))
    print()

    # --- Rapport général ---
    print("3. Rapport :")
    phrases_longues = []
    longueurs = longueur_phrases(texte)
    if longueurs:
        max_len = max(longueurs)
        for p in phrases:
            if len(p.split()) == max_len:
                phrases_longues.append(p)
    print("Phrase(s) la/les plus longue(s) :", phrases_longues)
    print("Diversité du vocabulaire :", round(diversite_vocabulaire(texte), 2))
    print("===============================")

# ----------------- Programme principal -----------------

nom = input("Entrez le nom du fichier texte (ex: data.txt) : ")

try:
    fichier = open(nom, 'r', encoding='utf-8')
    contenu = fichier.read()
    fichier.close()

    rapport(contenu)

except FileNotFoundError:
    print("Erreur : fichier introuvable.")
