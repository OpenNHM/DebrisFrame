"""
Plotting helper functions
"""

# load modules
import matplotlib.pyplot as plt
import numpy as np

# local imports
import avaframe.in3Utils.fileHandlerUtils as fU
import avaframe.out3Plot.plotUtils as pU


def plotCrossSection(crossSection, outputDir, outputName):
    """
    This function plots the terrain cross section

    Parameters
    -----------
    crossSection: dict
        dictionary containing
        the elevation of the cross-section cells and levee points,
        the path along (distance) along the cross-section cells
    outputDir: str or Path
        path to output directory of in2DFHyd module
    outputName: str
        name of the cross section-line shapefile, used as prefix of the plot name

    Returns
    --------
    Plot: .png
        saves plot in debris-flow directory
    """

    # plot cross section
    fig, ax = plt.subplots(figsize=(10, 8))

    ax.plot(crossSection["s"], crossSection["elevation"])
    ax.scatter(
        crossSection["sLevee"],
        crossSection["elevLevee"],
        color="red",
        label="Levee points",
    )
    ax.set_xlabel("distance [m]")
    ax.set_ylabel("elevation [m]")
    ax.grid(color="gray", linestyle="--", linewidth=0.5, alpha=0.6)
    ax.set_title("Cross Section")

    plt.legend()
    plt.tight_layout()

    # check if directory already exists
    path = outputDir / "Plots"
    fU.makeADir(path)

    fig.savefig(path / f"{outputName}_crossSection.png")
    plt.close(fig)


def plotRatingCurve(ratingCurve, crossSection, outputDir, outputName):
    """
    This function plots the terrain cross section
    and the corresponding rating curve

    Parameters
    -----------
    ratingCurve: dict
        dictionary containing
        thickness values/surface elevations and corresponding flow area
        min and max values of horizontal distance of flow area
    crossSection: dict
            dictionary containing
            the elevation of the cross-section cells,
            the path along (distance) along the cross-section cells
    outputDir: str or Path
            path to output directory of in2DFHyd module
    outputName: str
            name of the cross section-line shapefile, used as prefix of the plot name

    Returns
    --------
    Plot: .png
        saves plot in debris-flow directory
    """

    thickness = ratingCurve["thickness"]
    flowArea = ratingCurve["flowArea"]
    surfElev = ratingCurve["surfElev"]
    xmin = ratingCurve["xmin"]
    xmax = ratingCurve["xmax"]

    # plot cross section
    fig, ax = plt.subplots(ncols=1, nrows=2, figsize=(10, 8))

    ax[0].plot(crossSection["s"], crossSection["elevation"])
    ax[0].scatter(
        crossSection["sLevee"],
        crossSection["elevLevee"],
        color="red",
        label="Levee points",
    )
    for i, (elev, minimum, maximum) in enumerate(zip(surfElev, xmin, xmax)):
        elev = [elev] * len(minimum)
        ax[0].hlines(
            elev,
            xmin=minimum,
            xmax=maximum,
            linestyles="--",
            colors="black",
            lw=0.5,
            label="elevation increments" if i == 0 else "_nolegend_",
        )
    ax[0].set_xlabel("distance [m]"), ax[0].set_ylabel("elevation [m]")
    ax[0].grid(color="gray", linestyle="--", linewidth=0.5, alpha=0.6)
    ax[0].set_title("Cross Section")
    ax[0].legend()

    ax[1].plot(flowArea, thickness)
    ax[1].set_xlabel("flow area [m²]")
    ax[1].set_ylabel("flow thickness [m]")
    ax[1].grid(color="gray", linestyle="--", linewidth=0.5, alpha=0.6)
    ax[1].set_title("Rating Curve")

    plt.tight_layout()

    path = outputDir / "Plots"
    fU.makeADir(path)
    fig.savefig(path / f"{outputName}_ratingCurve.png")
    plt.close(fig)


def plotInputHydrograph(inputHydDict, outputDir, outputName):
    """
    Plot hydrograph and cumulative volume at release cross-section line

    Parameters
    -----------
    inputHydDict: dict
        dictionary containing
        timestep, discharge and release volume of the input hydrograph
    outputDir: str or Path
        path to output directory of in2DFHyd module
    outputName: str
        name of the cross section-line shapefile, used as prefix of the plot name

    Returns
    --------
    Plot: .png
        saves plot in debris-flow directory
    """

    t = inputHydDict["timestep"]
    discharge = inputHydDict["discharge"]
    volume = np.cumsum(inputHydDict["relVol"])

    fig, ax = plt.subplots(nrows=2, ncols=1, figsize=(pU.figW, pU.figH))
    ax[0].plot(t, discharge, color="brown")
    ax[1].plot(t[1:], volume, color="brown")

    ax[0].set_xlabel("time [s]")
    ax[0].set_ylabel("discharge [m³/s]")
    ax[0].grid(color="gray", linestyle="--", linewidth=0.5, alpha=0.6)
    ax[1].set_xlabel("time [s]")
    ax[1].set_ylabel("cumulative volume [m³]")
    ax[1].set_title(f"total cumulative volume = {np.max(volume):.02f} m³")
    ax[1].grid(color="gray", linestyle="--", linewidth=0.5, alpha=0.6)
    plt.suptitle(f"Input hydrograph")

    # check if directory already exists
    path = outputDir / "Plots"
    fU.makeADir(path)

    fig.savefig(path / f"{outputName}_inputHydrograph.png")
    plt.close(fig)
