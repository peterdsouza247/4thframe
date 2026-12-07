"""Manually draw the original schematic for racing chapter seven.

The paths are authored sketches. No vehicle integration or time optimisation is
performed; the independently stipulated time example is not derived from them.
"""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.path import Path as PlotPath
from matplotlib.patches import PathPatch
from matplotlib.lines import Line2D

ROOT = Path(__file__).resolve().parents[1]
FIG = ROOT / 'figures'
FIG.mkdir(exist_ok=True)


def path(vertices, codes):
    # Rotate and compress the construction into a compact schematic layout.
    return PlotPath([(y, 3.25-.5*x) for x, y in vertices], codes)


def build():
    M, L, C = PlotPath.MOVETO, PlotPath.LINETO, PlotPath.CURVE4
    centre = path([(0,-3),(0,0),(0,1.2),(.8,2),(2,2),
                   (4.5,2),(5.6,2),(6.5,2.8),(6.5,4),(6.5,6.5)],
                  [M,L,C,C,C,L,C,C,C,L])
    a = path([(-.15,-3),(-.15,-.2),(-.1,1),(.6,2.45),(2,2.45),
              (2.8,2.45),(3.45,1.65),(4.4,1.65),
              (5.75,1.65),(6.75,2.7),(6.75,4),(6.75,6.5)],
             [M,L,C,C,C,C,C,C,C,C,C,L])
    b = path([(-.35,-3),(-.35,-.5),(-.35,.9),(.9,1.55),(2.2,1.55),
              (4.5,1.55),(5.9,1.55),(6.85,2.7),(6.85,4),(6.85,6.5)],
             [M,L,C,C,C,L,C,C,C,L])
    fig, ax = plt.subplots(figsize=(6.5,2.85), layout='constrained')
    ax.set_aspect('equal');ax.set_xlim(-3.7,7.2);ax.set_ylim(-.65,4.0)
    ax.axis('off')
    for width, colour in [(43,'black'),(41,'#eeeeee')]:
        ax.add_patch(PathPatch(centre,fill=False,lw=width,edgecolor=colour,
                               capstyle='butt',joinstyle='round'))
    ax.add_patch(PathPatch(a,fill=False,lw=1.5,edgecolor='black',ls='--'))
    ax.add_patch(PathPatch(b,fill=False,lw=1.8,edgecolor='black'))
    ax.annotate('First bend',xy=(1.25,2.825),xytext=(.65,3.75),fontsize=10,
                ha='center',arrowprops={'arrowstyle':'->','lw':.8})
    ax.annotate('Next bend',xy=(3.2,.4),xytext=(.3,.125),fontsize=10,
                ha='center',arrowprops={'arrowstyle':'->','lw':.8})
    ax.annotate('',xy=(-1.6,3.25),xytext=(-2.5,3.25),
                arrowprops={'arrowstyle':'->','lw':1.2})
    ax.text(-3.45,3.75,'Travel',fontsize=9)
    ax.legend(handles=[Line2D([0],[0],color='black',ls='--',lw=1.5,
                              label='Use width, then reposition'),
                       Line2D([0],[0],color='black',lw=1.8,
                              label='Preserve a different approach')],
              loc='upper right',frameon=False,fontsize=9,bbox_to_anchor=(1,.94))
    ax.text(-3.45,-.55,'Original path sketches; no simulated or measured optimum',
            fontsize=8.5)
    fig.savefig(FIG/'connected-corners.png',dpi=180)
    plt.close(fig)


if __name__ == '__main__':
    build()
    print('Wrote figures/connected-corners.png')
