"""Regression: a visible distance must always describe the stationary lens focus."""
import importlib.util
from pathlib import Path
import unittest

spec=importlib.util.spec_from_file_location('demo',Path(__file__).with_name('render-demo.py'))
demo=importlib.util.module_from_spec(spec)
spec.loader.exec_module(demo)

class FocusReadoutTest(unittest.TestCase):
 def test_every_readout_matches_the_actual_lens_location(self):
  for frame in range(demo.FPS*demo.DURATION):
   state=demo.lens_state(frame/demo.FPS)
   if not state or state[0] is None:continue
   city,point,opacity=state
   self.assertEqual(point,demo.points[city],f'{frame/demo.FPS}s: {city} shown at another map position')
 def test_all_five_cities_have_a_readable_stop(self):
  expected={'Budapest':'85','Győr':'208','Pécs':'207','Szeged':'86','Debrecen':'192'}
  for city,start in demo.stops[1:]:
   state=demo.lens_state(start+1.2)
   self.assertEqual(state[0],city)
   self.assertEqual(demo.selected[city][1],expected[city])
 def test_corrected_numbers_are_at_the_city_name_windows(self):
  # The corrected Pécs/Debrecen apertures retain their own source glyphs;
  # neighbouring apertures now also contain their distinct printed values.
  image=demo.native_map(1).convert('RGB')
  def ink_count(center):
   x,y=center
   region=image.crop((x-18,y-18,x+18,y+18))
   return sum(max(region.getpixel((a,b)))<110 for a in range(36) for b in range(36) if (a-18)**2+(b-18)**2<16**2)
  for city,correct,neighbour in [('Pécs',(873,1531),(1051,1565)),('Debrecen',(2236,782),(2236,854))]:
   self.assertGreater(ink_count(correct),30,f'{city}: no number at the correct window')
   self.assertGreater(ink_count(neighbour),30,f'{city}: neighbouring distance is missing')
 def test_all_distance_apertures_have_original_printed_glyphs(self):
  self.assertEqual(len(demo.chosen),232)
  self.assertEqual(len({tuple(e['source_box']) for e in demo.registration['glyphs']}),232)
  self.assertLess(max(e['registration_error'] for e in demo.registration['glyphs']),10)
  image=demo.native_map(1).convert('RGB')
  for window in demo.chosen.values():
   x,y=demo.center(window['box'])
   crop=image.crop((round(x)-19,round(y)-16,round(x)+19,round(y)+16))
   ink=sum(max(pixel)<110 for pixel in crop.getdata())
   self.assertGreater(ink,15,f'{window["name"]}: empty aperture')
 def test_aperture_glyphs_are_cleanly_separated(self):
  # Ink outside a 38x28 center rectangle would be a neighbouring column
  # leaking through the opening, rather than the selected original value.
  for window in demo.chosen.values():
   x,y=demo.center(window['box'])
   region=demo.printed.crop((round(x)-23,round(y)-23,round(x)+23,round(y)+23))
   for yy in range(46):
    for xx in range(46):
     if 3<=xx<=42 and 8<=yy<=38:continue
     self.assertLess(region.getpixel((xx,yy))[3],40)
 def test_transitions_do_not_claim_a_distance_for_a_different_city(self):
  for city,start in demo.stops[1:]:
   for offset in [.04,.2,.42,.68,.84]:
    self.assertIsNone(demo.lens_state(start+offset)[0],f'{city}: early distance during travel')

if __name__=='__main__':unittest.main()
