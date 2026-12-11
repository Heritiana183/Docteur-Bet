#PROCHAIN MISE A JOUR : Le site peut faire un pari plus de 2
#Une valeur neutre est, après calcule, la côte divisé par le budget.

import math

def modification(budget, difference, benefice, gauche, null, droite, coteG, coteN, coteD):
    print("Le montant a ajouté ne doit pas dépasser le 50% du budget prévue")
    print()
    while True:
        print(f"{'GAUCHE({})'.format(coteG):<15}{'NULL({})'.format(coteN):<15}{'DROITE({})'.format(coteD):<15}")
        print(f"{gauche:<15}{null:<15}{droite:<15}")
        req = input("Votre choix?(G, N, D) : ").lower()
        print()
        if req not in ("g", "n", "d"): continue
        if difference == budget or difference < budget:
            if difference == budget:
                for i in range(10):
                    try:
                        augmentation = int(input("Montant : "))
                    except ValueError:
                        print("Erreur, réessayer")
                        continue
                    if augmentation <= 0 and augmentation > (budget/2):
                        print("Prix incorrecte")
                        continue
                    break
                else:
                    print("Vous avez déja essayé plusieurs fois")
                    break
                print()
                if req == "g":
                    newG = gauche + augmentation
                    newN = null - augmentation
                    newD = droite - augmentation
                    print("1er cas:")
                    print(f"{'GAUCHE':<15}{'NULL':<15}{'DROITE':<15}")
                    print(f"{round(newG):<15}{round(newN):<15}{round(droite):<15}{': Mise'}")
                    print(f"{round(newG * coteG):<15}{round(newN * coteN):<15}{round(droite * coteD):<15}{': Retour'}")
                    print(f"{'GAIN':<15}{'perte':<15}{'GAIN':<15}")
                    print()
                    print("2ème cas:")
                    print(f"{'GAUCHE':<15}{'NULL':<15}{'DROITE':<15}")
                    print(f"{round(newG):<15}{round(null - (augmentation/2)):<15}{round(droite - (augmentation/2)):<15}{': Mise'}")
                    print(f"{round(newG * coteG):<15}{round((null - (augmentation/2)) * coteN):<15}{round((droite - (augmentation/2)) * coteD):<15}{': Retour'}")
                    print(f"{'GAIN':<15}{'perte':<15}{'perte':<15}")
                    print()
                    print("3ème cas:")
                    print(f"{'GAUCHE':<15}{'NULL':<15}{'DROITE':<15}")
                    print(f"{round(newG):<15}{round(null):<15}{round(newD):<15}{': Mise'}")
                    print(f"{round(newG * coteG):<15}{round(null * coteN):<15}{round(newD * coteD):<15}{': Retour'}")
                    print(f"{'GAIN':<15}{'GAIN':<15}{'perte':<15}")
                elif req == "n":
                    newG = gauche - augmentation
                    newN = null + augmentation
                    newD = droite - augmentation
                    print("1er cas:")
                    print(f"{'GAUCHE':<15}{'NULL':<15}{'DROITE':<15}")
                    print(f"{round(newG):<15}{round(newN):<15}{round(droite):<15}{': Mise'}")
                    print(f"{round(newG * coteG):<15}{round(newN * coteN):<15}{round(droite * coteD):<15}{': Retour'}")
                    print(f"{'perte':<15}{'GAIN':<15}{'GAIN':<15}")
                    print()
                    print("2ème cas:")
                    print(f"{'GAUCHE':<15}{'NULL':<15}{'DROITE':<15}")
                    print(f"{round(gauche - (augmentation/2)):<15}{round(newN):<15}{round(droite - (augmentation/2)):<15}{': Mise'}")
                    print(f"{round((gauche - (augmentation/2)) * coteG):<15}{round(newN * coteN):<15}{round((droite - (augmentation/2)) * coteD):<15}{': Retour'}")
                    print(f"{'perte':<15}{'GAIN':<15}{'perte':<15}")
                    print()
                    print("3ème cas:")
                    print(f"{'GAUCHE':<15}{'NULL':<15}{'DROITE':<15}")
                    print(f"{round(gauche):<15}{round(newN):<15}{round(newD):<15}{': Mise'}")
                    print(f"{round(gauche * coteG):<15}{round(newN * coteN):<15}{round(newD * coteD):<15}{': Retour'}")
                    print(f"{'GAIN':<15}{'GAIN':<15}{'perte':<15}")
                elif req == "d":
                    newG = gauche - augmentation
                    newN = null - augmentation
                    newD = droite + droite
                    print("1er cas:")
                    print(f"{'GAUCHE':<15}{'NULL':<15}{'DROITE':<15}")
                    print(f"{round(newG):<15}{round(null):<15}{round(newD):<15}{': Mise'}")
                    print(f"{round(newG * coteG):<15}{round(null * coteN):<15}{round(newD * coteD):<15}{': Retour'}")
                    print(f"{'perte':<15}{'GAIN':<15}{'GAIN':<15}")
                    print()
                    print("2ème cas:")
                    print(f"{'GAUCHE':<15}{'NULL':<15}{'DROITE':<15}")
                    print(f"{round(gauche - (augmentation/2)):<15}{round(null - (augmentation/2)):<15}{round(newD):<15}{': Mise'}")
                    print(f"{round((gauche - (augmentation/2)) * coteG):<15}{round((null - (augmentation/2)) * coteN):<15}{round(newD * coteD):<15}{': Retour'}")
                    print(f"{'perte':<15}{'perte':<15}{'GAIN':<15}")
                    print()
                    print("3ème cas:")
                    print(f"{'GAUCHE':<15}{'NULL':<15}{'DROITE':<15}")
                    print(f"{round(gauche):<15}{round(newN):<15}{round(newD):<15}{': Mise'}")
                    print(f"{round(gauche * coteG):<15}{round(newN * coteN):<15}{round(newD * coteD):<15}{': Retour'}")
                    print(f"{'GAIN':<15}{'perte':<15}{'GAIN':<15}")
            elif difference < budget:
                print("Benefice : {}".format(benefice))
                print("Benefice /2 :", round(benefice/2))
                print("Benefice /3 :", round(benefice/3))
                separation = input("Vous voulez le divisé en combien?(1,2,3 pour les mettres dans chacun des choix) : ")
                print()
                if separation not in ("1", "2", "3"): continue
                else:
                    if separation == "1":
                        if req == "g": gauche += benefice
                        elif req == "n": null += benefice
                        elif req == "d": droite += benefice
                    elif separation == "2":
                        if req == "g":
                            gauche += round(benefice/2)
                            whereBenefe = input("Où mettre le bénéfice?(N, D) : ").lower()
                            print()
                            if whereBenefe not in ("n", "d"): continue
                            else:
                                if whereBenefe == "n": null += round(benefice/2)
                                elif whereBenefe == "d": droite += round(benefice/2)
                        elif req == "n":
                            null += round(benefice/2)
                            whereBenefe = input("Où mettre le bénéfice?(G, D) : ").lower()
                            print()
                            if whereBenefe not in ("g", "d"): continue
                            else:
                                if whereBenefe == "g": gauche += round(benefice/2)
                                elif whereBenefe == "d": droite += round(benefice/2)
                        elif req == "d":
                            droite += round(benefice/2)
                            whereBenefe = input("Où mettre le bénéfice?(G, N) : ").lower()
                            print()
                            if whereBenefe not in ("g", "n"): continue
                            else:
                                if whereBenefe == "g": gauche += round(benefice/2)
                                elif whereBenefe == "n": null += round(benefice/2)
                    elif separation == "3":
                        gauche += round(benefice/3)
                        null += round(benefice/3)
                        droite += round(benefice/3)
                    print(f"{'GAUCHE':<15}{'NULL':<15}{'DROITE':<15}")
                    print(f"{round(gauche):<15}{round(null):<15}{round(droite):<15}{': Mise'}")
                    print(f"{round(gauche * coteG):<15}{round(null * coteN):<15}{round(droite * coteD):<15}{': Retour'}")
                    print(f"{'GAIN':<15}{'GAIN':<15}{'GAIN':<15}")
        elif difference > budget:
            marge = difference - budget
            print("Budget réel :", difference)
            if req == "g":
                newG = gauche + marge
                newN = null - marge
                newD = droite - marge
                print("1er cas:")
                print(f"{'GAUCHE':<15}{'NULL':<15}{'DROITE':<15}")
                print(f"{round(newG):<15}{round(newN):<15}{round(droite):<15}{': Mise'}")
                print(f"{round(newG * coteG):<15}{round(newN * coteN):<15}{round(droite * coteD):<15}{': Retour'}")
                print(f"{'GAIN':<15}{'perte':<15}{'perte':<15}")
                print()
                print("2ème cas:")
                print(f"{'GAUCHE':<15}{'NULL':<15}{'DROITE':<15}")
                print(f"{round(newG):<15}{round(null - (marge/2)):<15}{round(droite - (marge/2)):<15}{': Mise'}")
                print(f"{round(newG * coteG):<15}{round((null - (marge/2)) * coteN):<15}{round((droite - (marge/2)) * coteD):<15}{': Retour'}")
                print(f"{'GAIN':<15}{'perte':<15}{'perte':<15}")
                print()
                print("3ème cas:")
                print(f"{'GAUCHE':<15}{'NULL':<15}{'DROITE':<15}")
                print(f"{round(newG):<15}{round(null):<15}{round(newD):<15}{': Mise'}")
                print(f"{round(newG * coteG):<15}{round(null * coteN):<15}{round(newD * coteD):<15}{': Retour'}")
                print(f"{'GAIN':<15}{'perte':<15}{'perte':<15}")
            elif req == "n":
                newG = gauche - marge
                newN = null + marge
                newD = droite - marge
                print("1er cas:")
                print(f"{'GAUCHE':<15}{'NULL':<15}{'DROITE':<15}")
                print(f"{round(newG):<15}{round(newN):<15}{round(droite):<15}{': Mise'}")
                print(f"{round(newG * coteG):<15}{round(newN * coteN):<15}{round(droite * coteD):<15}{': Retour'}")
                print(f"{'perte':<15}{'GAIN':<15}{'perte':<15}")
                print()
                print("2ème cas:")
                print(f"{'GAUCHE':<15}{'NULL':<15}{'DROITE':<15}")
                print(f"{round(gauche - (marge/2)):<15}{round(newN):<15}{round(droite - (marge/2)):<15}{': Mise'}")
                print(f"{round((gauche - (marge/2)) * coteG):<15}{round(newN * coteN):<15}{round((droite - (marge/2)) * coteD):<15}{': Retour'}")
                print(f"{'perte':<15}{'GAIN':<15}{'perte':<15}")
                print()
                print("3ème cas:")
                print(f"{'GAUCHE':<15}{'NULL':<15}{'DROITE':<15}")
                print(f"{round(gauche):<15}{round(newN):<15}{round(newD):<15}{': Mise'}")
                print(f"{round(gauche * coteG):<15}{round(newN * coteN):<15}{round(newD * coteD):<15}{': Retour'}")
                print(f"{'perte':<15}{'GAIN':<15}{'perte':<15}")
            elif req == "d":
                newG = gauche - marge
                newN = null - marge
                newD = droite + marge
                print("1er cas:")
                print(f"{'GAUCHE':<15}{'NULL':<15}{'DROITE':<15}")
                print(f"{round(newG):<15}{round(null):<15}{round(newD):<15}{': Mise'}")
                print(f"{round(newG * coteG):<15}{round(null * coteN):<15}{round(newD * coteD):<15}{': Retour'}")
                print(f"{'perte':<15}{'perte':<15}{'GAIN':<15}")
                print()
                print("2ème cas:")
                print(f"{'GAUCHE':<15}{'NULL':<15}{'DROITE':<15}")
                print(f"{round(gauche - (marge/2)):<15}{round(null - (marge/2)):<15}{round(newD):<15}")
                print(f"{round((gauche - (marge/2)) * coteG):<15}{round((null - (marge/2)) * coteN):<15}{round(newD * coteD):<15}{': Retour'}")
                print(f"{'perte':<15}{'perte':<15}{'GAIN':<15}")
                print()
                print("3ème cas:")
                print(f"{'GAUCHE':<15}{'NULL':<15}{'DROITE':<15}")
                print(f"{round(gauche):<15}{round(newN):<15}{round(newD):<15}{': Mise'}")
                print(f"{round(gauche * coteG):<15}{round(newN * coteN):<15}{round(newD * coteD):<15}{': Retour'}")
                print(f"{'perte':<15}{'perte':<15}{'GAIN':<15}")
        break
                    

def result():
    while True:
        print()
        try:
            budget = int(input("Votre budget : "))
            coteG = float(input("Cote pour l equipe côté GAUCHE :"))
            coteN = float(input("Cote pour le NUL :"))
            coteD = float(input("Cote pour l equipe côté DROITE :"))
            if budget < 2000 or coteG < 1 or coteN < 1 or coteD < 1:
                print("Erreur d entré")
                continue
        except ValueError:
            print("Erreur")
            continue
        valeurG = round(budget/coteG)
        valeurN = round(budget/coteN)
        valeurD = round(budget/coteD)
        differenceBudget = valeurG + valeurN + valeurD
        surbenefice = budget - differenceBudget #Sur bénéfice en Ar
        print()
        if differenceBudget > budget: 
            print("Attention! Paris non-recommendé")
            print("Marge = ", differenceBudget-budget)
        elif differenceBudget == budget: print("Paris faisable")
        else: print("Vous avez", surbenefice, " de bénéfice à part")
        print()
        print("Pour les valeurs neutres")
        print(f"{'GAUCHE({})'.format(coteG):<15}{'NULL({})'.format(coteN):<15}{'DROITE({})'.format(coteD):<15}")
        print(f"{valeurG:<15}{valeurN:<15}{valeurD:<15}")
        print()
        req = input("Confirmé?(O/n)").lower()
        if req == "o": modification(budget, differenceBudget, surbenefice, valeurG, valeurN, valeurD, coteG, coteN, coteD)
        print()
        req2 = input("Changer de valeurs?(O/n)").lower()
        if req2 != "o" and req2 != "oui": break


def information():
    print()
    print("=== DOCTEUR BET ===")
    print()
    print("Docteur Bet est un outil qui t'aide à gérer tes paris sportifs.")
    print("Il te permet de répartir ton budget sur les 3 issues d'un match :")
    print("équipe de gauche, match nul, équipe de droite.")
    print()
    print("Fonctionnement :")
    print("1 - Tu entres ton budget et les cotes des 3 issues.")
    print("2 - L'outil calcule la répartition neutre : la mise sur chaque issue")
    print("    pour que le retour soit le même, quelle que soit l'issue gagnante.")
    print("3 - Tu ajustes ensuite les mises selon ton intuition (augmenter")
    print("    une issue, en baisser une ou deux autres).")
    print("4 - L'outil te montre, pour chaque issue, ton retour, ton gain ou ta perte.")
    print("5 - Après le match, tu entres le résultat réel et l'outil")
    print("    met à jour tes statistiques (gains, pertes, bilan total).")
    print()
    print("Attention : la répartition neutre est toujours légèrement négative,")
    print("car les cotes contiennent la marge du bookmaker.")
    print()


while True:
    print("1. Jouer")
    print("2. Informations")
    print("3. Quitter")
    req = input("Entrer : ")
    if req not in ("1","2","3"):
        print("Réessayé")
        continue
    elif req == "1":
        print("A part les quotes, les autres montants demandé et émit sont tous en ARIARY")
        print("Minimum pour le budget est de 2000Ar")
        result()
    elif req == "2": information()
    elif req == "3": break