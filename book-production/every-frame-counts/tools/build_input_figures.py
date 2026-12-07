"""Manually draw original input/contact figures for F4 and R4.

No commercial game assets, captured collision data or measured device traces.
The response curves are algebraic examples, not a vehicle simulation.
"""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Patch
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
FIG = ROOT / 'figures'


def punch_regions():
    fig, axes = plt.subplots(1, 3, figsize=(6.5, 2.65))
    for ax, label, reach, active in zip(
            axes, ['Startup', 'Active', 'Recovery'], [1.45, 2.55, 2.05],
            [False, True, False]):
        ax.set_xlim(0, 3.3); ax.set_ylim(-.05, 3.6)
        ax.set_aspect('equal'); ax.axis('off'); ax.set_title(label, fontsize=10)
        # Vulnerable coverage of an invented torso and extended arm.
        ax.add_patch(Rectangle((.55, .75), .85, 1.8, facecolor='#dddddd',
                               edgecolor='#888888', lw=.8))
        ax.add_patch(Rectangle((1.25, 1.95), reach-1.25, .38,
                               facecolor='#dddddd', edgecolor='#888888', lw=.8))
        ax.add_patch(Circle((.98, 2.85), .28, facecolor='#dddddd',
                            edgecolor='#888888', lw=.8))
        # A visible stick pose provides context, without implying an exact fit.
        ax.plot([.98, .98], [2.45, 1.25], color='black', lw=2)
        ax.plot([.98, .6], [1.25, .2], color='black', lw=2)
        ax.plot([.98, 1.4], [1.25, .2], color='black', lw=2)
        ax.plot([.98, 1.25, reach-.08], [2.25, 2.12, 2.12], color='black', lw=2)
        ax.add_patch(Circle((reach-.08, 2.12), .075, color='black'))
        # Body region has a different purpose from strike/vulnerability.
        ax.add_patch(Rectangle((.68, .55), .62, 1.95, fill=False,
                               edgecolor='black', ls='--', lw=1.1))
        if active:
            ax.add_patch(Rectangle((2.15, 1.87), .7, .52,
                                   facecolor='white', edgecolor='black',
                                   hatch='////', alpha=.9, lw=1.2))
    handles = [Patch(facecolor='#dddddd', edgecolor='#888888', label='Vulnerable'),
               Patch(facecolor='white', edgecolor='black', hatch='////', label='Active strike'),
               Patch(facecolor='white', edgecolor='black', ls='--', label='Body')]
    fig.legend(handles=handles, loc='lower center', ncol=3, frameon=False,
               fontsize=9, bbox_to_anchor=(.5, .015))
    fig.subplots_adjust(left=.02, right=.98, top=.88, bottom=.19, wspace=.18)
    fig.savefig(FIG/'punch-regions.png', dpi=180)
    plt.close(fig)


def steering_curves():
    x = np.linspace(0, 1, 201)
    fig, ax = plt.subplots(figsize=(6.5, 2.30), layout='constrained')
    ax.plot(x, x, color='black', lw=1.5, ls='--', label='Linear request')
    ax.plot(x, x*x, color='black', lw=1.8, label='Squared request')
    ax.scatter([.5, .5], [.5, .25], color='black', s=18, zorder=4)
    ax.annotate('0.50', (.5, .5), xytext=(.36, .61), fontsize=9,
                arrowprops={'arrowstyle':'-', 'lw':.7})
    ax.annotate('0.25', (.5, .25), xytext=(.56, .15), fontsize=9,
                arrowprops={'arrowstyle':'-', 'lw':.7})
    ax.set(xlim=(0, 1), ylim=(0, 1),
           xlabel='Usable positive stick travel', ylabel='Fraction of steering range')
    ax.set_xticks([0, .25, .5, .75, 1]); ax.set_yticks([0, .25, .5, .75, 1])
    ax.tick_params(labelsize=9)
    ax.grid(color='#dddddd', lw=.6)
    ax.legend(loc='upper left', frameon=False, fontsize=9)
    fig.savefig(FIG/'steering-curves.png', dpi=180)
    plt.close(fig)


if __name__ == '__main__':
    FIG.mkdir(exist_ok=True)
    punch_regions()
    steering_curves()
    print('Wrote figures/punch-regions.png and figures/steering-curves.png')
