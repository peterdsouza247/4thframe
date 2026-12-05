import sys,unittest
from pathlib import Path
import fitz

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from cover_geometry import paperback,hardcover

class CoverGeometry(unittest.TestCase):
    def test_reference_templates_match_exactly(self):
        references=[(ROOT/'kdp-hardback-template-reference.pdf',504,720,80,'Premium colour'),
                    (ROOT/'references/engineering-220-bw.pdf',432,648,220,'Black and white'),
                    (ROOT/'references/science-322-colour.pdf',432,648,322,'Premium colour'),
                    (ROOT/'references/science-322-bw.pdf',432,648,322,'Black and white')]
        checked=0
        for path,w,h,pages,ink in references:
            if not path.exists():continue
            page=fitz.open(path)[0];g=hardcover(w,h,pages,ink)
            self.assertEqual(g['media'],[page.rect.width,page.rect.height])
            blue=sorted({float(x['rect'].x0) for x in page.get_drawings() if x['color']==(0.,0.,1.) and x['rect'].width<.001})
            for actual,expected in zip(g['folds'],blue[1:3]):self.assertAlmostEqual(actual,expected,places=3)
            checked+=1
        self.assertGreater(checked,0)

    def test_spines_follow_actual_pages_and_paper(self):
        a=paperback(432,648,220,'Black and white');b=paperback(432,648,222,'Black and white')
        self.assertAlmostEqual(b['media'][0]-a['media'][0],2*.002252*72)
        colour=paperback(432,648,322,'Premium colour');gray=paperback(432,648,322,'Black and white')
        self.assertGreater(colour['media'][0],gray['media'][0])
        self.assertEqual(colour['media'][1],666)

    def test_invalid_case_page_count_is_rejected(self):
        for pages in [75,81,552]:
            with self.assertRaises(ValueError):hardcover(432,648,pages,'Black and white')

if __name__=='__main__':unittest.main()
