#################################
# Auteur : Baptiste Penel       #
# mail : baptistepenel@orange.fr#
# dernière édition : 07/12/2026 #
#################################


# Ce fichier contient les fonction nécessaires à l'obtention des figures, excepté les cartes
# celle du cycle annuel ainsi que celle du test de Mann Kendall sur Tmean et TX, et enfin celle
# avec le réchauffement de toutes les stations pour toutes les saisons sur un bar plot


import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec
import numpy as np
import pymannkendall as mk


########## CATÉGORIES ##############
##  categories sur le réchauffment
peninsule = ['Marambio', 'Esperanza', 'Orcadas', 'Vernadsky', 'Rothera']
cote_est = ['Novolazarevskaya', 'Syowa', 'Mawson', 'Davis', 'Casey', 'Dumont_Durville', 'Halley', 'Neumayer']
interieur = ['Amundsen_Scott', 'Vostok', 'McMurdo'] #sans Concordia car elle se réchauffe très différement entre été et hiver
## catégories sur la température moyenne
moins_cinq = ['Esperanza', 'Orcadas', 'Vernadsky', 'Rothera']
moins_dix = ['Novolazarevskaya', 'Marambio', 'Dumont_Durville', 'Syowa', 'Mawson', 'Davis', 'Casey']
moins_vingt = ['Halley', 'McMurdo', 'Neumayer']
moins_cinquante_cinq = ['Vostok', 'Concordia', 'Amundsen_Scott']
## catégories géographiques
ouest = ['Marambio', 'Esperanza', 'Orcadas', 'Vernadsky', 'Rothera', 'Halley', 'Neumayer']
est = ['Novolazarevskaya', 'Syowa', 'Mawson', 'Davis', 'Casey', 'Dumont_Durville', 'McMurdo', 'Concordia', 'Vostok']
terres = ['Vostok', 'Concordia', 'Amundsen_Scott']
cote = ['Marambio', 'Esperanza', 'Orcadas', 'Vernadsky', 'Rothera', 'Halley', 'Neumayer', 'Novolazarevskaya', 'Syowa', 'Mawson', 'Davis', 'Casey', 'Dumont_Durville', 'McMurdo']
basses_latitudes = ['Halley', 'Vostok', 'Concordia', 'McMurdo', 'Amundsen_Scott']
hautes_latitudes = ['Marambio', 'Esperanza', 'Orcadas', 'Vernadsky', 'Rothera', 'Neumayer', 'Novolazarevskaya', 'Syowa', 'Mawson', 'Davis', 'Casey', 'Dumont_Durville']
## toutes les stations
all_stations = ['Marambio', 'Esperanza', 'Orcadas', 'Vernadsky', 'Rothera', 'Neumayer', 'Novolazarevskaya', 'Syowa', 'Mawson', 'Davis', 'Casey', 'Dumont_Durville', 'Halley', 'Vostok', 'Concordia', 'McMurdo', 'Amundsen_Scott']
####################################

### les données des stations sont contenues dans le ficgier 'allsta_Tanomaly.csv'
allsta = pd.read_csv('allsta_Tanomaly.csv')
allsta.index = pd.to_datetime(allsta['DATE'])
allsta = allsta.drop('DATE', axis=1)


mask_hiver = (allsta.index.month > 5) & (allsta.index.month < 9)
mask_ete = (allsta.index.month > 11) | (allsta.index.month < 3)




def create_draggable_annotation(text, x, y, ax):
    """Crée une annotation qui peut être déplacée avec la souris"""
    bbox_args = dict(boxstyle="square", facecolor="white")
    annotation = ax.annotate(text, xy=(x, y), fontsize=15)#, bbox=bbox_args)
    annotation.draggable()
    return annotation


def test_MK(categorie, ax, variable='Tanomaly', label='', resample=None, mask=None, title=''):
    """"Fonction qui effectue un test de Mann Kendall sur les stations dans categorie
    et affiche l'annomalie de température et superposé dessus la droite du modèle calculé
    par le test, si celui-ci obtien une p value inférieure à 0.05"""
    units = (365*10)
    cat = [variable + '_' + i for i in categorie]
    datas = allsta[cat].mean(axis=1)
    if not mask is None:
        datas = datas[mask]
    datas = datas['1980':'2021']
    if not resample is None:
        datas = datas.resample(resample).mean()
        if resample == 'YE':
            units = 10
        elif resample == 'ME':
            units = (12*10)
    res = mk.original_test(datas)
    ax.plot(datas, label=label)
    ax.set_title(title + f' : p value = {res.p:.2}', fontsize=20, weight='bold')
    ax.set_ylabel('Anomalie de Température (°C)', fontsize=20)
    ax.set_xlabel('Année', fontsize=20)

    if res.p <= 0.05:
        model = np.arange(datas.shape[0])*res.slope + res.intercept
        ax.plot(datas.index, model, label=f'Modèle Mann-Kendall : pente = {units*res.slope:.2} °C/10ans')
        create_draggable_annotation(f'{units*res.slope:.2} °C/10ans',5, 0.5, ax)
        create_draggable_annotation(f'p value = {res.p:.2}',5, 1, ax)
    else:
        create_draggable_annotation(f'p value = {res.p:.2}',5, 0.5, ax)
    ax.legend(fontsize=15)


def test_MK_multiples(categorie, ax,variable='Tanomaly', title='', resample=None):
    """"Fonction qui effectue un test de Mann Kendall sur les stations dans categorie
    et affiche l'annomalie de température et superposé dessus la droite du modèle calculé
    par le test, si celui-ci obtien une p value inférieure à 0.05"""
    units = (365*10)
    cat = [variable + '_' + i for i in categorie]
    datas = allsta[cat]['1960':'2021'].mean(axis=1)
    if not resample is None:
        datas = datas.resample(resample).mean()
        if resample == 'YE':
            units = 10
        elif resample == 'ME':
            units = (12*10)
    res = mk.original_test(datas)
    ax.plot(datas, label='Anomalies de températures')
    ax.set_title(title + f' : p value = {res.p:.2}', size=20, weight='bold')
    ax.set_ylabel('Température (°C)', fontsize=20)
    ax.set_xlabel('Année', fontsize=20)
    if res.p <= 0.05:
        model = np.arange(datas.shape[0])*res.slope + res.intercept
        ax.plot(datas.index, model, label='Modèle Mann-Kendall')
        create_draggable_annotation(f'{units*res.slope:.2} °C/10ans',10, 0.5, ax)
    ax.legend()


def plot_rechauffement_categories_rechauffement():
    """affiche le résultat du test de Mann Kendall
    sur les catégories basées sur le réchauffement. Les données
    sont rééchantillonnées annuellement. Après l'appel de la
    fonction un plt.show() est nécessaire pour afficher la figure."""
    fig = plt.figure(constrained_layout=True)
    gs = GridSpec(2, 2, figure=fig)
    ax1 = fig.add_subplot(gs[0, :])
    ax2 = fig.add_subplot(gs[1, :-1])
    ax3 = fig.add_subplot(gs[1:, -1])

    test_MK_multiples(interieur, ax1, title='Intérieur', resample='YE')
    test_MK_multiples(cote_est, ax2, title='côtes', resample='YE')
    test_MK_multiples(peninsule, ax3, title='Péninsule', resample='YE')
    plt.show()


def plot_concordia_all_seasons():
    """affiche le résultat du test de Mann Kendall
    sur la station de Concordia. Les données
    sont rééchantillonnées annuellement. Et les masques
    été et hiver sont utilisés sur deux des trois graphes. Après l'appel de la
    fonction un plt.show() est nécessaire pour afficher la figure."""
    fig = plt.figure(constrained_layout=True)
    gs = GridSpec(2, 2, figure=fig)
    ax1 = fig.add_subplot(gs[0, :])
    ax2 = fig.add_subplot(gs[1, :-1])
    ax3 = fig.add_subplot(gs[1:, -1])

    test_MK(['Concordia'], label='Anomalie de température à Concordia', resample='ME', ax=ax1, title='Année')
    test_MK(['Concordia'], label='Anomalie de température à Concordia', resample='ME', mask=mask_ete, ax=ax2, title='Été')
    test_MK(['Concordia'], label='Anomalie de température à Concordia', resample='ME', mask=mask_hiver, ax=ax3, title='Hiver')
    plt.show()


def plot_esperanza():
    """affiche le résultat du test de Mann Kendall
    sur la statioon d'Esperanza. Les données
    sont rééchantillonnées annuellement. Après l'appel de la
    fonction un plt.show() est nécessaire pour afficher la figure."""
    fig, ax = plt.subplots(1, 1)
    test_MK(['Esperanza'], ax, 'Tanomaly', resample='YE', label='Anomalie de température moyenne anuelle', title='Esperanza')
    plt.show()


def plot_rechauffement_categories_climat():
    """affiche le résultat du test de Mann Kendall
    sur les catégories basées sur la température moyenne. Les données
    sont rééchantillonnées annuellement. Après l'appel de la
    fonction un plt.show() est nécessaire pour afficher la figure."""
    fig, ax = plt.subplots(2, 2)
    test_MK_multiples(moins_cinq, ax[0, 0], title='Stations ~ -5°C', resample='YE')
    test_MK_multiples(moins_dix, ax[0, 1], title='Stations ~ -10°C', resample='YE')
    test_MK_multiples(moins_vingt, ax[1, 0], title='Stations ~ -20°C', resample='YE')
    test_MK_multiples(moins_cinquante_cinq, ax[1, 1], title='Stations ~ -55°C', resample='YE')
    fig.tight_layout(pad=0.0001)
    plt.show()


def plot_rechauffement_est_ouest():
    """affiche le résultat du test de Mann Kendall
    sur les catégories est et ouest. Les données
    sont rééchantillonnées annuellement. Après l'appel de la
    fonction un plt.show() est nécessaire pour afficher la figure."""
    fig, ax = plt.subplots(1, 2)
    test_MK_multiples(est, ax[1], title='Est', resample='YE')
    test_MK_multiples(ouest, ax[0], title='Ouest', resample='YE')
    plt.show()

