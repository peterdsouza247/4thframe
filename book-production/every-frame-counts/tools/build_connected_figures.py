"""Regenerate the original figures for manuscript batch two, manually.

Run with the same matplotlib dependency used by build_review_pack.py.
All numbers and diagrams are explanatory models, not retail telemetry.
"""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

ROOT = Path(__file__).resolve().parents[1]
FIG = ROOT / 'figures'
FIG.mkdir(exist_ok=True)
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10,
                     'savefig.facecolor': 'white'})


def pressure():
    fig, axes = plt.subplots(3, 1, figsize=(6.5, 4.4), sharex=True,
                             layout='constrained')
    for ax, arrival, label in zip(axes, [-1, 3, 8],
                                  ['Continued restriction', 'Challenge caught',
                                   'Challenge can interrupt']):
        ax.axvspan(-3, 0, fc='#e4e4e4', ec='black', hatch='//', lw=.6)
        ax.axvline(0, c='black', lw=.7)
        ax.axvline(5, c='#444444', lw=1, ls='--')
        ax.plot(arrival, .5, 'o', c='black', ms=6)
        ax.text(arrival, .69, f'Follow-up scheduled at {arrival}',
                ha='center', fontsize=9,
                bbox={'facecolor': 'white', 'edgecolor': 'none', 'pad': 1})
        ax.text(5, .16, 'Challenge would reach at 5', ha='center', fontsize=9)
        ax.set_title(label, loc='left', fontsize=11, fontweight='bold')
        ax.set_ylim(0, 1); ax.set_xlim(-4, 11); ax.set_yticks([])
        for side in ['left', 'right', 'top']:
            ax.spines[side].set_visible(False)
    axes[-1].set_xticks([-3, 0, 3, 5, 8, 10])
    axes[-1].set_xlabel("Ticks from end of first attack's blockstun (0)")
    fig.savefig(FIG / 'pressure-gaps.png', dpi=180)
    plt.close(fig)


def loads():
    fig, ax = plt.subplots(figsize=(6.5, 2.7), layout='constrained')
    for y, front, rear in [(1, 4905, 4905), (0, 5905, 3905)]:
        ax.barh(y, front, height=.55, fc='#c2c2c2', ec='black', label='Front' if y else None)
        ax.barh(y, rear, left=front, height=.55, fc='white', ec='black',
                hatch='//', label='Rear' if y else None)
        ax.text(front/2, y, f'Front {front:,} N', ha='center', va='center')
        ax.text(front+rear/2, y, f'Rear {rear:,} N', ha='center', va='center',
                bbox={'facecolor': 'white', 'edgecolor': 'none', 'pad': 1})
    ax.set_yticks([1, 0], ['At rest', 'Braking'])
    ax.set_xlim(0, 10200); ax.set_xticks([0, 2500, 5000, 7500, 9810])
    ax.set_xlabel('Supported vertical load (newtons)')
    ax.set_title('Both totals remain 9,810 N', loc='left', fontweight='bold', fontsize=12)
    for side in ['left', 'right', 'top']:
        ax.spines[side].set_visible(False)
    fig.savefig(FIG / 'braking-loads.png', dpi=180)
    plt.close(fig)


def feedback():
    fig, ax = plt.subplots(figsize=(6.5, 3.8), layout='constrained')
    ax.set_xlim(-.1, 9.1); ax.set_ylim(0, 5.2); ax.axis('off')

    def box(x, y, w, h, label, colour='#eeeeee'):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.06',
                                   fc=colour, ec='black', lw=1))
        ax.text(x+w/2, y+h/2, label, ha='center', va='center', fontsize=10)

    def arrow(a, b):
        ax.add_patch(FancyArrowPatch(a, b, arrowstyle='-|>',
                                     mutation_scale=11, color='black', lw=1))

    box(2.8, 4.1, 3.4, .7, 'Selected vehicle state\nSlip, contact, motion')
    for x, label in [(0.2, 'Audio\nMap, mix and play'),
                     (3.2, 'Wheel or gamepad\nScale, filter and output'),
                     (6.2, 'Camera\nFrame and stabilise')]:
        box(x, 2.45, 2.6, .8, label)
        arrow((4.5, 4.02), (x+1.3, 3.33))
        arrow((x+1.3, 2.37), (4.5, 1.53))
    box(2.8, .73, 3.4, .72, 'Player interprets cues\nNext input', '#d5d5d5')
    # The loop passes around the three output channels, without crossing labels.
    ax.plot([2.72, -.02, -.02, 2.65], [1.09, 1.09, 4.45, 4.45],
            color='black', lw=1)
    arrow((2.5, 4.45), (2.72, 4.45))
    ax.text(.05, .15, 'Illustrative design; no measured timing or device equivalence',
            fontsize=9)
    fig.savefig(FIG / 'feedback-paths.png', dpi=180)
    plt.close(fig)


if __name__ == '__main__':
    pressure(); loads(); feedback()
    print('Wrote pressure-gaps.png, braking-loads.png and feedback-paths.png')
