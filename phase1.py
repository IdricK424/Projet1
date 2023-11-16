import argparse
import datetime
import requests
import json

def analyser_commande():

    """symbole = ['A', 'AAPL','C','GOOG','HOG','HPQ','INTC','IBM',
                'LUV','MMM','MSFT','T','TGT','TXN','XOM','WMT']"""
    
    parser = argparse.ArgumentParser(description="Extraction de valeurs historiques pour un ou plusieurs symboles boursiers.",                                    )
    parser.add_argument('symbole', nargs='+',
                         help="Nom d'un symbole boursier")
    parser.add_argument('-d', '--debut',
                        type=datetime.date.fromisoformat,
                        help="Date recherchée la plus ancienne (format: AAAA-MM-JJ)")
    parser.add_argument('-f', '--fin',
                        type=datetime.date.fromisoformat,
                        help="Date recherchée la plus récente (format: AAAA-MM-JJ)")  
    parser.add_argument('-v', '--valeur',metavar='', choices= ['fermeture','ouverture','min','max','volume'],
                        default='fermeture',
                        type=str, help='La valeur désirée (par défaut: fermeture)')
    
    return parser.parse_args()


def produire_historique(symbole, date_d, date_f, type):
    debut=datetime.date(year = 2019, month = 2, day = 18)
    fin=datetime.date(2019, 2, 24)
    print(debut)
    print(f"fin=datetime.date({debut.year}, {debut.month}, {debut.day})")

    
    url = f'https://pax.ulaval.ca/action/{symbole}/historique/'

    params = {
        'debut': date_d,
        'fin': date_f,
    }

    reponse = requests.get(url=url, params=params)
   

    if reponse.status_code == 200:
        data = json.loads(reponse.text)
        historique = data.get('historique', {})
        valeur = [(date, values[type]) for date, values in historique.items()]
        return valeur
    else:
        print('Erreur lors de la recuparation des donnees pour {symbole}: {response.text}')
        return []
    
if __name__ == '__main__':
    args = analyser_commande()

   