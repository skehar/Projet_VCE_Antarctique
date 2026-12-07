######################################################
# Auteur : Baptiste Penel                            #
# mail : baptiste.penel@etu.univ-grenoble-alpes.fr   #
# dernière édition : 07/12/2026                      #
######################################################


# Ce fichier permet d'afficher la carte de toutes les stations avec
# pour chaque station un point dont la couleur représente le réchauffement
# obtenu par un test de Mann Kendall, ce réchauffement est considéré comme
# nul lorsque la p value donnée par le test est supérieur à 0.05



import cartopy.feature
import matplotlib.path as mpath
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import cartopy.crs as ccrs
import pymannkendall as mk
import matplotlib

all_stations = ['Amundsen_Scott',
                'Casey',
                'Davis',
                'Concordia',
                'Dumont_Durville',
                'Esperanza',
                'Vernadsky',
                'Halley',
                'Marambio',
                'Mawson',
                'McMurdo',
                'Neumayer',
                'Novolazarevskaya',
                'Orcadas',
                'Rothera',
                'Syowa',
                'Vostok']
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
autres_coeff = []
p_values = []
for i in all_stations:
    coeff, p_value = test_MK([i], resample='ME', mask=mask_hiver)
    p_values.append(p_value)
    if p_value <= 0.05:
        coeff_rechauffement.append(coeff)
        autres_coeff.append(0.0)
    else:
        coeff_rechauffement.append(0.0)
        autres_coeff.append(coeff)



cmap = matplotlib.cm.get_cmap('inferno')
norm = matplotlib.colors.Normalize(vmin=min(coeff_rechauffement), vmax=max(coeff_rechauffement))
stations = pd.read_csv("waypoint_stations.csv", sep=';')
stations['color'] = [cmap(norm(i))[:3] for i in coeff_rechauffement]
fig = plt.figure(figsize=[20, 11])

ax1 = plt.subplot(1, 1, 1, projection=ccrs.SouthPolarStereo())

# Limiter la carte à -60 degrés de latitude et en dessous.
ax1.set_extent([-180, 180, -90, -65], ccrs.PlateCarree())

ax1.add_feature(cartopy.feature.LAND)
ax1.add_feature(cartopy.feature.OCEAN)

ax1.gridlines()

theta = np.linspace(0, 2*np.pi, 100)
center, radius = [0.5, 0.5], 0.63
verts = np.vstack([np.sin(theta), np.cos(theta)]).T
circle = mpath.Path(verts * radius + center)

ax1.set_boundary(circle, transform=ax1.transAxes)
for i in range(len(stations['longitude'])):
    ax1.plot(stations['longitude'][i], stations['latitude'][i], marker='.', color=stations['color'][i], markersize=20, transform=ccrs.Geodetic(), linestyle='')

# plt.savefig("carte_stations.pdf", bbox_inches='tight', dpi=200)
plt.imshow([[]], cmap='inferno', vmin=min(coeff_rechauffement), vmax=max(coeff_rechauffement))
plt.colorbar(None, pad=0.1).set_label(label='Réchauffement (°C/décénie)', size=15)


plt.show()
