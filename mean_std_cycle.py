#################################################
# Auteure : Anna Jenny                          #
# mail : anna.jenny@etu.univ-grenoble-alpes.fr  #
# dernière édition : 07/12/2026                 #
#################################################

# Ce fichier permet d'afficher les graphe des cycle annuels des températures
# moyennes et maximales (Tmean et TX), avec toutes les stations superposées.

import pandas as pd 
import matplotlib.pyplot as plt
import numpy as np
from scipy.signal import savgol_filter

# gestion des données des stations

all_stations = ['Marambio', 'Esperanza', 'Orcadas', 'Vernadsky',
                'Rothera', 'Neumayer', 'Novolazarevskaya', 'Syowa',
                'Mawson', 'Davis', 'Casey', 'Dumont_Durville', 'Halley',
                'Vostok', 'Concordia', 'McMurdo', 'Amundsen_Scott']

allsta = pd.read_csv('allsta.csv')
allsta.index = pd.to_datetime(allsta['DATE'])
allsta = allsta.drop('DATE', axis=1)
allsta_resampled = allsta.groupby(allsta.index.day_of_year).mean()
allsta_resampled_std = allsta.groupby(allsta.index.day_of_year).std()


# initialisation

mean_Tmean = []
mean_Tmax = []
std_Tmean = []
std_Tmax = []
x = np.arange(0,366)


# moyennes et écarts-type des Tmean des différentes stations

for i in all_stations:
    variable = 'Tmean_' + i
    mean_Tmean = savgol_filter(allsta_resampled[variable], window_length=55, polyorder=2)
    plt.subplot(2, 2, 1)
    plt.plot(x, mean_Tmean, label=i)
    plt.title('Cycle annuel des Tmean', weight='bold', fontsize=15)
    plt.xlabel('Jour de l\'année', fontsize=15)
    plt.ylabel('Température (°C)', fontsize=15)
    std_Tmean = savgol_filter(allsta_resampled_std[variable], window_length=55, polyorder=2)
    plt.subplot(2, 2, 2)
    plt.plot(x, std_Tmean, label=i)
    plt.title('Variabilité de Tmean', weight='bold', fontsize=15)
    plt.xlabel('Jour de l\'année', fontsize=15)
    plt.ylabel('Ecart type (°C)', fontsize=15)

    
    variable_bis = 'TX_' + i
    mean_Tmax = savgol_filter(allsta_resampled[variable_bis], window_length=55, polyorder=2)
    plt.subplot(2, 2, 3)
    plt.plot(x, mean_Tmax, label=i)
    plt.title('Cycle annuel des Tmax', weight='bold', fontsize=15)
    plt.xlabel('Jour de l\'année', fontsize=15)
    plt.ylabel('Température (°C)', fontsize=15)
    std_Tmax = savgol_filter(allsta_resampled_std[variable_bis], window_length=55, polyorder=2)
    plt.subplot(2, 2, 4)
    plt.plot(x, std_Tmax, label=i)
    plt.title('Variabilité de Tmax', weight='bold', fontsize=15)
    plt.xlabel('Jour de l\'année', fontsize=15)
    plt.ylabel('Ecart type (°C)', fontsize=15)
    #plt.legend(loc="center right")
    

# affichage 

plt.tight_layout(pad=0.001)
plt.legend(loc='right', fontsize=9)
plt.show()