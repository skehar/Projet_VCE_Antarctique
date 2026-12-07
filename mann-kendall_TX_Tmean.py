#################################################
# Auteure : Anna Jenny                          #
# mail : anna.jenny@etu.univ-grenoble-alpes.fr  #
# dernière édition : 07/12/2026                 #
#################################################

# Ce fichier permet d'afficher le bar plot résultant du test de
# Mann Kendall sur toutes les stations de 'allsta.csv' les variables
# Tmean et Tmax sont représentées côte à côte

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import pymannkendall as mk

allsta = pd.read_csv('allsta.csv')
allsta.index = pd.to_datetime(allsta['DATE'])
allsta = allsta.drop('DATE', axis=1)

all_stations = ['Marambio', 'Esperanza', 'Orcadas', 'Vernadsky',
                'Rothera', 'Neumayer', 'Novolazarevskaya', 'Syowa',
                'Mawson', 'Davis', 'Casey', 'Dumont_Durville', 'Halley',
                'Vostok', 'Concordia', 'McMurdo', 'Amundsen_Scott']


mask_hiver = (allsta['1960':'2021'].index.month > 5) & (allsta['1960':'2021'].index.month < 9)
mask_ete = (allsta['1960':'2021'].index.month > 11) | (allsta['1960':'2021'].index.month < 3)

units = (365*10)
slope_Tmean = []
slope_Tmax = []
allsta_resampled = allsta.resample('YE').mean()
x = np.arange(len(all_stations))

for i in all_stations:
    variable = 'Tmean_' + i
    res_Tmean = mk.original_test(allsta_resampled[variable])
    if res_Tmean.p <= 0.05:
        slope_Tmean.append(res_Tmean.slope*10)
    else:
        slope_Tmean.append(0.0)

for i in all_stations:
    variable = 'TX_' + i
    res_Tmax = mk.original_test(allsta_resampled[variable])
    if res_Tmax.p <= 0.05:
        slope_Tmax.append(res_Tmax.slope*10)
    else:
        slope_Tmax.append(0.0)

plt.bar(x+1/7, slope_Tmean, width=0.3, color='forestgreen', label='Températures moyennes journalières')
plt.bar(x-1/7, slope_Tmax, width=0.3, color='darkorange', label='Températures maximales journalières')
plt.title('Réchauffement des stations')
plt.ylabel('Réchauffement (°C/décade)', fontsize=20)
plt.xticks(x, all_stations, rotation=45, ha='right', fontsize=15)
plt.legend(fontsize=15)
plt.show()


