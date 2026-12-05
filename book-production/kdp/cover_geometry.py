"""KDP cover geometry, calibrated against the included official templates.

Hardcover dimensions use the 15 mm turn-in, 10 mm hinge, 5/6 mm board
allowances and 4.8 mm binding allowance measured from the official references.
The final MediaBox uses the same nearest-point rounding as those PDF templates.
"""
from math import floor

def paperback(width,height,pages,ink):
    factor=.002347 if ink=='Premium colour' else .002252
    spine=pages*factor*72
    return {'media':[2*width+spine+18,height+18], 'folds':[width+9,width+9+spine],
            'back':[9,9], 'right_edge':2*width+spine+9,
            'barcode':[width+9-171,34,144,86.4]}

def hardcover(width,height,pages,ink):
    if not 76<=pages<=550:
        raise ValueError('Hardcover production requires an even page count from 76 to 550.')
    if pages%2:
        raise ValueError('Round the interior to an even page count before calculating covers.')
    mm=72/25.4
    wrap=15*mm;board_w=width+5*mm;board_h=height+6*mm
    spine=pages*(.002347 if ink=='Premium colour' else .002252)*72+4.8*mm
    physical_w=2*wrap+2*board_w+spine;physical_h=2*wrap+board_h
    left_fold=wrap+board_w;right_fold=left_fold+spine
    back_hinge=left_fold-10*mm;front_hinge=right_fold+10*mm
    return {'media':[floor(physical_w+.5),floor(physical_h+.5)],
            'back':[wrap,wrap+9], 'right_edge':physical_w-wrap,
            'folds':[left_fold,right_fold], 'hinges':[back_hinge,front_hinge],
            'barcode':[back_hinge-18-144,wrap+27,144,86.4]}
