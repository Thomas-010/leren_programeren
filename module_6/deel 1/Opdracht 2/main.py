import data
import functions

def bedien_klant():
    print(data.WELKOMSTTEKST)

    klant_type = functions.vraag_klant_type()

    if klant_type == 'Particulier':
        functions.bedien_particuliere_klant()
    elif klant_type == 'Zakelijk':
        functions.bedien_zakelijke_klant()

def main():
    while True:
        bedien_klant()
        functions.wacht_op_enter()

main()
