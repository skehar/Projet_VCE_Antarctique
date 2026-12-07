######################################################
# Auteur : Baptiste Penel                            #
# mail : baptiste.penel@etu.univ-grenoble-alpes.fr   #
# dernière édition : 07/12/2026                      #
######################################################

# Ce fichier affiche un bar plot de toutes les stations du fichier 'allsta_Tanomaly.csv'
# Les valeurs affichées dans ce graphe sont les résultats des test de Mann Kendall
# réalisés sur chacune des stations avec ou sans un masque saisonnier.
# Les données des annomalies de Température sont rééchantillonées pour être annuelles.



import matplotlib.pyplot as plt
import numpy as np
import pandas as pd 
import pymannkendall as mk

all_stations = ['Marambio', 'Esperanza', 'Orcadas', 'Vernadsky', 'Rothera', 'Neumayer', 'Novolazarevskaya', 'Syowa', 'Mawson', 'Davis', 'Casey', 'Dumont_Durville', 'Halley', 'Vostok', 'Concordia', 'McMurdo', 'Amundsen_Scott']

allsta = pd.read_csv('allsta_Tanomaly.csv')
allsta.index = pd.to_datetime(allsta['DATE'])
allsta = allsta.drop('DATE', axis=1)

mask_hiver = (allsta['1960':'2021'].index.month > 5) & (allsta['1960':'2021'].index.month < 9)
mask_ete = (allsta['1960':'2021'].index.month > 11) | (allsta['1960':'2021'].index.month < 3)


def test_MK(categorie, variable='Tanomaly', resample=None, mask=None):
    units = (365*10)
    cat = [variable + '_' + i for i in categorie]
    datas = allsta[cat]['1960':'2021'].mean(axis=1)
    if not mask is None:
        datas = datas[mask]
    if not resample is None:
        datas = datas.resample(resample).mean()
        if resample == 'YE':
            units = 10
        elif resample == 'ME':
            units = (12*10)
    res = mk.original_test(datas)
    return res.slope*units, res.p



coeff_rechauffement = []
for i in all_stations:
    coeff, p_value = test_MK([i], resample='ME')
    if p_value <= 0.05:
        coeff_rechauffement.append(coeff)
    else:
        coeff_rechauffement.append(0.0)

coeff_rechauffement_ete = []
for i in all_stations:
    coeff, p_value = test_MK([i], resample='ME', mask=mask_ete)
    if p_value <= 0.05:
        coeff_rechauffement_ete.append(coeff)
    else:
        coeff_rechauffement_ete.append(0.0)
coeff_rechauffement_hiver = []
for i in all_stations:
    coeff, p_value = test_MK([i], resample='ME', mask=mask_hiver)
    if p_value <= 0.05:
        coeff_rechauffement_hiver.append(coeff)
    else:
        coeff_rechauffement_hiver.append(0.0)

x = np.arange(len(all_stations))

plt.bar(x, coeff_rechauffement, label='Tendance marquée sur toute l\'année', width=0.8, color='forestgreen')
plt.bar(x-1/5, coeff_rechauffement_ete, label='Tendance marquée sur l\'été', width=0.4, color='orangered', alpha=0.7)
plt.bar(x+1/4.7, coeff_rechauffement_hiver, label='Tendance marquée sur l\'hiver', width=0.4, color='mediumblue', alpha=0.7)
plt.ylabel('Réchauffement (°C/10ans)', fontsize=25)
plt.xticks(x, all_stations, rotation=45, ha='right', size=20)
plt.legend(fontsize=20)
plt.show()
