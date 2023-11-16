"""Module permettant de generer l'historique de symboles boursiers"""
import argparse
import datetime
import json
import requests

def analyser_commande():
    """Générer un interpréteur de commande."""
    parser = argparse.ArgumentParser(description='Extraction de valeurs historiques '
                                     'pour un ou plusieurs symboles boursiers.')
    parser.add_argument('symbole', nargs='+',
                         help="Nom d'un symbole boursier")
    parser.add_argument('-d', '--début',
                        type=datetime.date.fromisoformat,
                        help="Date recherchée la plus ancienne (format: AAAA-MM-JJ)")
    parser.add_argument('-f', '--fin',
                        type=datetime.date.fromisoformat,
                        help="Date recherchée la plus récente (format: AAAA-MM-JJ)")
    parser.add_argument('-v', '--valeur', choices= ['fermeture','ouverture','min','max','volume'],
                        default='fermeture',
                        type=str, help='La valeur désirée (par défaut: fermeture)')
    return parser.parse_args()

def produire_historique(symboles, début, fin, valeur_d):
    """Retourne un tuple (date, valeur) correspondant à l'historique demandé"""
    url = f'https://pax.ulaval.ca/action/{symboles}/historique/'
    params = {
        'début': début,
        'fin': fin,
    }
    reponse = requests.get(url=url, params=params)
    if reponse.status_code == 200:
        data = json.loads(reponse.text)
        historique = data.get('historique', {})
        valeur = [(datetime.date.fromisoformat(date), values[valeur_d])
                for date, values in historique.items()]
        return sorted(valeur)
    print(f'Erreur lors de la récuparation des données pour {symboles}: {reponse.text}')
    return []

if __name__ == '__main__':
    args = analyser_commande()
    for symbole in args.symbole:
        if args.début:
            date_d = args.début
        else:
            date_d = args.fin
        if args.fin:
            date_f = args.fin
        else:
            date_f = datetime.date.today()
        print(f'titre={symbole}: valeur={args.valeur}, début={repr(date_d)}, fin={repr(date_f)}')
        print(produire_historique(symbole, date_d, date_f, args.valeur))
