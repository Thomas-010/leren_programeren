import data
import functions

def main():
    print(data.WELKOMSTTEKST)

    bolletjes = 0
    hoorntjes = 0
    bakjes = 0
    doorgaan = True

    while doorgaan:
        aantal = functions.vraag_aantal_bolletjes()

        verpakking = functions.vraag_verpakking(aantal)

        bolletjes += aantal
        if verpakking == 'hoorntje':
            hoorntjes += 1
        else:
            bakjes += 1

        doorgaan = functions.vraag_nog_een_bestelling()

        
    print()
    print(data.BON_TITEL)
    print()

    producten = [('Bolletjes', bolletjes, data.PRIJS_BOLLETJE),
                 ('Hoorntjes', hoorntjes, data.PRIJS_HOORNTJE),
                 ('Bakjes', bakjes, data.PRIJS_BAKJE)]

    for naam, aantal, prijs in producten:
        if aantal > 0:
            print(functions.maak_bonregel(naam, aantal, prijs))

    print(data.BON_STREEP)
    print(functions.maak_totaalregel(functions.bereken_totaal(bolletjes, hoorntjes, bakjes)))
    print()
    print(data.BEDANKT)

main()