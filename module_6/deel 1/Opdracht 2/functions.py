import data


def vraag_aantal_bolletjes():
    while True:
        aantal = input(data.VRAAG_AANTAL)

        if aantal.isdigit():
            aantal = int(aantal)

            if data.MIN_BOLLETJES <= aantal <= data.MAX_BOLLETJES:
                return aantal

            elif aantal > data.MAX_BOLLETJES:
                print(data.FOUT_GROOT)
        else:
            print(data.FOUT_INVOER)


def vraag_smaak(nummer):
    while True:
        keuze = input(data.VRAAG_SMAAK.format(nummer)).lower().strip()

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

def wacht_op_enter():
    input(data.VRAAG_ENTER)