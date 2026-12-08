import data
import functions

def bedien_klant():
    print(data.WELKOMSTTEKST)

    smaak_aantallen = {}
    for smaak in data.SMAKEN.values():
        smaak_aantallen[smaak] = 0

    hoorntjes = 0
    bakjes = 0
    topping_prijs = 0
    doorgaan = True

    while doorgaan:
        aantal = functions.vraag_aantal_bolletjes()

        for nummer in range(1, aantal + 1):
            smaak = functions.vraag_smaak(nummer)
            smaak_aantallen[smaak] += 1

        verpakking = functions.vraag_verpakking(aantal)

        if verpakking == 'hoorntje':
            hoorntjes += 1
        else:
            bakjes += 1

        topping = functions.vraag_topping()
        topping_prijs += functions.bereken_prijs_bolletje(topping, aantal, verpakking)
        
        doorgaan = functions.vraag_nog_een_bestelling()

    
    producten = []
    for smaak, aantal in smaak_aantallen.items():
        producten.append(('B.' + smaak, aantal, data.PRIJS_BOLLETJE))
    producten.append(('Hoorntje', hoorntjes, data.PRIJS_HOORNTJE))
    producten.append(('Bakje', bakjes, data.PRIJS_BAKJE))

    print()
    print(data.BON_TITEL)
    print()

    for naam, aantal, prijs in producten:
        if aantal > 0:
            print(functions.maak_bonregel(naam, aantal, prijs))

    if topping_prijs > 0:
        print(functions.maak_bedragregel('Topping', topping_prijs))
        
    print(data.BON_STREEP)
    print(functions.maak_bedragregel('Totaal', functions.bereken_totaal(producten, topping_prijs)))
    print()
    print(data.BEDANKT)

def main():
    while True:
        bedien_klant()
        functions.wacht_op_enter()

main()