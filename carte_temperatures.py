######################################################
# Auteur : Baptiste Penel                            #
# mail : baptiste.penel@etu.univ-grenoble-alpes.fr   #
# dernière édition : 07/12/2026                      #
######################################################

# Ce fichier affiche la carte de l'Antarctique avec toutes les stations marquées.
# Pour réaliser la carte il est nécessaire d'avoir le fichier 'waypoint_stations.csv'
# qui contient les coordonnées de chaque station ainsi que l'endroit où placer les annotations.
# Les stations ont un point de couleur qui correspond à la température moyenne de la station.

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




temp_moy = []
for i in all_stations:
    name = 'Tmean_'+i
    coeff = allsta[name]['1960':'2021'].resample('YE').mean().mean()
    temp_moy.append(coeff)




cmap = matplotlib.cm.get_cmap('inferno')
norm = matplotlib.colors.Normalize(vmin=min(temp_moy), vmax=max(temp_moy))
stations = pd.read_csv("waypoint_stations.csv", sep=';')
stations['color'] = [cmap(norm(i))[:3] for i in temp_moy]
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

for i in range(17):
        ax1.annotate(stations['Location'][i], xy=(stations['longitude'][i], stations['latitude'][i]),
                xytext=(stations['long_label'][i], stations['lat_label'][i]),
                arrowprops=dict(facecolor='black', shrink=0.05, width=1, headwidth=4, headlength=5),
                horizontalalignment='left', verticalalignment='top',transform=ccrs.Geodetic())

# plt.savefig("carte_stations.pdf", bbox_inches='tight', dpi=200)
plt.imshow([[]], cmap='inferno', vmin=min(temp_moy), vmax=max(temp_moy))
plt.colorbar(None, pad=0.1).set_label(label='Température moyenne (°C)', size=15)


plt.show()
