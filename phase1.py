import argparse
import datetime
import requests
import json

def analyser_commande():

    
    parser = argparse.ArgumentParser(description="Extraction de valeurs historiques pour un ou plusieurs symboles boursiers.",                                    )
    parser.add_argument('symboles', narg='+',metavar='symboles',
                         help="Nom d'un symbole boursier")
    parser.add_argument('-d', '--debut',
                        type=datetime.date.fromisoformat,
                        help="Date recherchée la plus ancienne (format: AAAA-MM-JJ)")
    parser.add_argument('-f', '--fin',
                        type=datetime.date.fromisoformat,
                        help="Date recherchée la plus récente (format: AAAA-MM-JJ)")  
    parser.add_argument('-v', '--valeur', choices= ['fermeture','ouverture','min','max','volume'],
                        default='fermeture',
                        type=str, help='La valeur désirée (par défaut: fermeture)')   
    return parser.parse_args()

def produire_historique(symbole, date_d, date_f, type):
    url = f'https://pax.ulaval.ca/action/{symbole}/historique/'
    params = {
        'début': date_d,
        'fin': date_f,
    }
    reponse = requests.get(url=url, params=params)
   
    if reponse.status_code == 200:
        data = json.loads(reponse.text)
        historique = data.get('historique', {})
        valeur = [(date, values[type]) for date, values in historique.items()]
        return valeur
    else:
        print(f'Erreur lors de la récuparation des données pour {symbole}: {reponse.text}')
        return []
    
if __name__ == '__main__':
    args = analyser_commande()

    for symbole in args.symboles:
        if args.debut:
            date_d = args.debut
        else:
            date_d = args.fin
        if args.fin:
            date_f = args.fin
        else:
            date_f = str(datetime.date.today())
    
        historique = produire_historique(symbole, date_d, date_f, args.valeur)
        

   