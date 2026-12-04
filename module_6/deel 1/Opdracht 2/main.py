import data
import functions

def main():
    print(data.WELKOMSTTEKST)

    doorgaan = True

    while doorgaan:
        aantal = functions.vraag_aantal_bolletjes()

        verpakking = functions.vraag_verpakking(aantal)

        doorgaan = functions.vraag_nog_een_bestelling()

        
    print(data.BEDANKT)
    print('-----------------------------------')
    print(functions.toon_bestelling(aantal, verpakking))
    print('-----------------------------------')

main()