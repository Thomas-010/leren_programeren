import data


def vraag_aantal(vraag, minimum, maximum):
    while True: 
        aantal = input(vraag)

        if aantal.isdigit():
            aantal = int(aantal)

            if minimum <= aantal <= maximum:
                return aantal

            elif aantal > maximum:
                print(data.FOUT_GROOT)
            else:
                print(data.FOUT_INVOER)
        else:
            print(data.FOUT_INVOER)


def vraag_aantal_bolletjes():
    return vraag_aantal(data.VRAAG_AANTAL, data.MIN_BOLLETJES, data.MAX_BOLLETJES)

def vraag_aantal_liters():
    return vraag_aantal(data.VRAAG_AANTAL_LITERS, data.MIN_LITERS, data.MAX_LITERS)

def vraag_keuze(vraag, opties):
    while True:
        keuze = input(vraag).lower().strip()

        if keuze in opties:
            return opties[keuze]

        print(data.FOUT_INVOER)

def vraag_klant_type():
    return vraag_keuze(data.VRAAG_PARTI_ZAKKLANT, data.KLANTEN)

def vraag_smaak(nummer):
    while True:
        keuze = input(data.VRAAG_SMAAK.format(nummer)).lower().strip()

        if keuze in data.SMAKEN:
            return data.SMAKEN[keuze]

        print(data.FOUT_INVOER)

def vraag_smaak_liter(nummer):
    while True:
        keuze = input(data.VRAAG_SMAAK_LITER.format(nummer)).lower().strip()

        if keuze in data.SMAKEN:
            return data.SMAKEN[keuze]

        print(data.FOUT_INVOER)

def vraag_topping():
    while True:
        keuze = input(data.VRAAG_TOPPING).lower().strip()

        if keuze in data.TOPPINGS:
            return data.TOPPINGS[keuze]

        print(data.FOUT_INVOER)

def bereken_prijs_bolletje(topping, aantal, verpakking):
    if topping == 'Slagroom':
        return data.PRIJS_SLAGROOM
    elif topping == 'Sprinkels':
        return aantal *data.PRIJS_SPRINKELS
    elif topping == 'Caramel saus':
        if verpakking == 'hoorntje':
            return aantal * data.PRIJS_SAUS_HOORNTJE
        else:
            return aantal * data.PRIJS_SAUS_BAKJE
    return 0


def vraag_verpakking(aantal):
    if aantal >= 4:
        print(f'Dan krijgt u van mij een bakje met {aantal} bolletjes ijs.')
        return 'bakje'
    
    while True:
        verpakking = input(data.VRAAG_VERPAKKING.format(aantal)).lower().strip()

        if verpakking == 'hoorntje' or verpakking == 'bakje':
            return verpakking

        print(data.FOUT_INVOER)
        

def vraag_nog_een_bestelling():
    while True:
        antwoord = input(data.VRAAG_OPNIEUW).lower().strip()

        if antwoord == 'ja':
            return True
        elif antwoord == 'nee':
            return False

        print(data.FOUT_INVOER)

def maak_bonregel(naam, aantal, prijs):
    return f'{naam:<14}{aantal:>2} x €{prijs:.2f}   = €{aantal * prijs:.2f}'
                 
def maak_bedragregel(naam, bedrag):
    return f'{naam:<27}= €{bedrag:.2f}'

def bereken_totaal(producten, topping_prijs):
    totaal = topping_prijs

    for naam, aantal, prijs in producten:
        totaal += aantal * prijs

    return round(totaal, 2)

def bereken_btw_inclusief(totaal):
    return round(totaal * data.BTW_PERCENTAGE / (100 + data.BTW_PERCENTAGE), 2)

def wacht_op_enter():
    input(data.VRAAG_ENTER)

def bedien_particuliere_klant():
    smaak_aantallen = {}
    for smaak in data.SMAKEN.values():
        smaak_aantallen[smaak] = 0

    hoorntjes = 0
    bakjes = 0
    topping_prijs = 0
    doorgaan = True

    while doorgaan:
        aantal = vraag_aantal_bolletjes()

        for nummer in range(1, aantal + 1):
            smaak = vraag_smaak(nummer)
            smaak_aantallen[smaak] += 1

        verpakking = vraag_verpakking(aantal)

        if verpakking == 'hoorntje':
            hoorntjes += 1
        else:
            bakjes += 1

        topping = vraag_topping()
        topping_prijs += bereken_prijs_bolletje(topping, aantal, verpakking)
        
        doorgaan = vraag_nog_een_bestelling()

    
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
            print(maak_bonregel(naam, aantal, prijs))

    if topping_prijs > 0:
        print(maak_bedragregel('Topping', topping_prijs))
        
    print(data.BON_STREEP)
    print(maak_bedragregel('Totaal', bereken_totaal(producten, topping_prijs)))
    print()
    print(data.BEDANKT)



def bedien_zakelijke_klant():
    aantal = vraag_aantal_liters()

    producten = []

    for nummer in range(1, aantal + 1):
        smaak = vraag_smaak_liter(nummer)

        gevonden = False

        for index in range(len(producten)):
            if producten[index][0] == 'Liter ' + smaak:
                naam, aantal_producten, prijs = producten[index]
                producten[index] = (naam, aantal_producten + 1, prijs)
                gevonden = True
                break

        if not gevonden:
            producten.append(('Liter ' + smaak, 1, data.PRIJS_LITER))

    totaal = bereken_totaal(producten, 0)
    btw = bereken_btw_inclusief(totaal)

    print()
    print(data.BON_TITEL)
    print()

    for naam, aantal, prijs in producten:
        print(maak_bonregel(naam, aantal, prijs))

    print(data.BON_STREEP)
    print(maak_bedragregel('Totaal', totaal))
    print(maak_bedragregel('BTW (9%)', btw))
    print()
    print(data.BEDANKT)
