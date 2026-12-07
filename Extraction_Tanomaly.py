######################################################
# Auteur : Baptiste Penel                            #
# mail : baptiste.penel@etu.univ-grenoble-alpes.fr   #
# dernière édition : 07/12/2026                      #
######################################################


# Ce fichier permet d'enregistrer dans un fichier 'allsta_Tanomaly.csv' en plus
# les anomalies de température pour chaque jour pour chaque station.
# Il est naicessaire d'avoir auparavant exécuté le fichier Extraction_stations.py
# qui crée le fichier source à partir duquel les anomalies de températures sont calculées.

import pandas as pd
import matplotlib.pyplot as plt
from scipy.signal import savgol_filter # on va appliquer un filtre de Savitzky-Golay pour lisser nos données


all_stations = ['Marambio', 'Esperanza', 'Orcadas', 'Vernadsky', 'Rothera', 'Neumayer', 'Novolazarevskaya', 'Syowa', 'Mawson', 'Davis', 'Casey', 'Dumont_Durville', 'Halley', 'Vostok', 'Concordia', 'McMurdo', 'Amundsen_Scott']

allsta = pd.read_csv('allsta.csv')
allsta.index = pd.to_datetime(allsta['DATE'])
allsta = allsta.drop('DATE', axis=1)

allsta_resampled = allsta.groupby(allsta.index.day_of_year).mean()
smoothed = pd.DataFrame()
for i in all_stations:
    variable = 'Tmean_' + i
    smoothed = savgol_filter(allsta_resampled[variable], window_length=55, polyorder=2)
    sta = pd.DataFrame(allsta[variable])
    sta['day_of_year'] = [pd.Period(j, freq='D').day_of_year for j in sta.index]
    allsta['Tanomaly_' + i] = [round(sta[variable][j] - smoothed[sta['day_of_year'][j]-1], 2) for j in sta.index]

allsta.to_csv('allsta_Tanomaly.csv')
