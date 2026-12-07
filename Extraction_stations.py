######################################################
# Auteur : Baptiste Penel                            #
# mail : baptiste.penel@etu.univ-grenoble-alpes.fr   #
# dernière édition : 07/12/2026                      #
######################################################

# Ce Fichier permet de rassembler toutes les données des stations dans un seul fichier allsta.csv
# Tous les fichiers des stations doivent dans un premier temps êtres rassemblés dans un dossier "Antarctic_stations"

import pandas as pd
import os as os



liste_noms = []
liste_chemin  = []
for root, dirs, files in os.walk("/home/baptiste/Documents/Boulot/M1 scahc/stats_climat/Projet/Antarctic_stations", topdown=False):
    for name in files:
        liste_chemin.append(root + '/' + name)
        liste_noms.append(name[:-18])


sta_merged = pd.read_csv(liste_chemin[0], na_values='-')
sta_merged.index = pd.to_datetime(sta_merged['DATE'], format='mixed', dayfirst=False)
sta_merged = sta_merged.drop('DATE', axis=1)



for i in range(1, len(liste_noms)):
    sta_tmp = pd.read_csv(liste_chemin[i], na_values='-')
    sta_tmp.index = pd.to_datetime(sta_tmp['DATE'], format='mixed', dayfirst=False)
    sta_tmp = sta_tmp.drop('DATE', axis=1)
    sta_tmp = sta_tmp.loc[~sta_tmp.index.duplicated(keep='first'), :]
    sta_merged = sta_merged.merge(sta_tmp, how='outer',
        left_index=True, right_index=True, suffixes=('', '_'+liste_noms[i]))

sta_merged = sta_merged.rename(columns={'Tmean': 'Tmean_Orcadas', 'TX': 'TX_Orcadas'})
print(sta_merged.columns)
sta_merged.to_csv('allsta.csv')
