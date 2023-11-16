import argparse
import datetime

def analyser_commande():

    symbole = ['A', 'AAPL','C','GOOG','HOG','HPQ','INTC','IBM',
                'LUV','MMM','MSFT','T','TGT','TXN','XOM','WMT']
    
    parser = argparse.ArgumentParser(description="Extraction de valeurs historiques pour un ou plusieurs symboles boursiers.",
                                      )
    
    parser.add_argument('-d', '--debut', metavar='',
                        type=datetime.date.fromisoformat,
                        help="Date recherchée la plus ancienne (format: AAAA-MM-JJ)")
    parser.add_argument('-f', '--fin', metavar='',
                        type=datetime.date.fromisoformat,
                        help="Date recherchée la plus récente (format: AAAA-MM-JJ)"
                        )
    parser.add_argument('symbole', nargs='+',
                        type=str, help="Nom d'un symbole boursier")
    parser.add_argument('-v', '--valeur',metavar='', choices= ['fermeture','ouverture','min','max','volume'],
                        default='fermeture',
                        type=str, help='La valeur désirée (par défaut: fermeture)')
    
    parser.parse_args()
    #args.date = datetime.date.fromisoformat(args.date)
    #print(type(args.date), args.date)
    return parser.parse_args()

def produire_historique(symbole, date_d, date_f, type):
    debut=datetime.date(year = 2019, month = 2, day = 18)
    fin=datetime.date(2019, 2, 24)
    print(debut)
    print(f"fin=datetime.date({debut.year}, {debut.month}, {debut.day})")