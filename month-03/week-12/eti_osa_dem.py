
import matplotlib.pyplot as plt
import numpy as np


def eti_osa_dem_map(low_elevation_mask, clipped):

    # Plot low-elevation area

    # Mask NoData cells and cells with elevation above 5 m
    dem = np.ma.masked_where(low_elevation_mask == False, clipped)

    fig, ax = plt.subplots(figsize=(6, 8))

    # Plot only valid low-elevation cells
    image = ax.imshow(dem[0], cmap='terrain')

    # Add a colour bar representing elevation in metres
    fig.colorbar(image, ax=ax, label='Eti-Osa Elevation (m)')

    ax.set_title('Low-Elevation Areas (≤ 5 m) — Eti-Osa LGA')

    ax.set_axis_off()

    fig.savefig(
            'month-03/week-12/eti_osa_low_elevation_dem.png',
            dpi=150,
            bbox_inches='tight'
        )

    print('Saved eti_osa_low_elevation_dem.png')

