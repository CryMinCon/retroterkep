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
  image=demo.native_map(5).convert('RGB')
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
  image=demo.native_map(5).convert('RGB')
  for window in demo.chosen.values():
   x,y=demo.center(window['box'])
   crop=image.crop((round(x)-19,round(y)-16,round(x)+19,round(y)+16))
   ink=sum(max(crop.getpixel((xx,yy)))<110 for yy in range(crop.height) for xx in range(crop.width))
   self.assertGreater(ink,15,f'{window["name"]}: empty aperture')
 def test_all_nine_origin_names_pass_the_globe(self):
  stops={round(demo.sheet_column(i/25)) for i in range(195)
         if abs(demo.sheet_column(i/25)-round(demo.sheet_column(i/25)))<.0001}
  self.assertEqual(stops,set(range(9)))
  x,y=round(demo.gx),round(demo.gy)
  views={demo.native_map(i).crop((x-40,y-90,x+40,y+90)).tobytes() for i in range(9)}
  self.assertEqual(len(views),9)
 def test_numbers_and_names_are_on_the_same_moving_sheet(self):
  # Every aperture must sample the same translated paper, including between
  # registered city columns. This catches masking a single city's data before
  # motion, which made following names and values disappear in the old demo.
  for column in [0,.35,1.6,4.2,5,7.75,8]:
   image=demo.native_map(column)
   offset=round(-column*demo.PITCH)
   for window in demo.windows.values():
    x,y=map(round,demo.center(window['box']))
    self.assertEqual(image.getpixel((x,y)),demo.paper.getpixel((x-offset,y)))
  before,after=demo.native_map(0),demo.native_map(5)
  changed=0
  for window in demo.chosen.values():
   x,y=map(round,demo.center(window['box']));box=(x-16,y-14,x+16,y+14)
   changed+=before.crop(box).tobytes()!=after.crop(box).tobytes()
  self.assertGreater(changed,200)
 def test_transitions_do_not_claim_a_distance_for_a_different_city(self):
  for city,start in demo.stops[1:]:
   for offset in [.04,.2,.42,.68,.84]:
    self.assertIsNone(demo.lens_state(start+offset)[0],f'{city}: early distance during travel')
 def test_sidebar_uses_the_printed_column_for_each_origin(self):
  # Independently reviewed examples from the original nine-column PDF.
  cases=[(0,'Szeged',25),(1.4,'Budapest',81),(2.2,'Pécs',41),
         (3,'Debrecen',192),(3.8,'Pécs',129),(4.6,'Szeged',68),
         (5.4,'Győr',44),(6.2,'Debrecen',101),(7,'Győr',39)]
  for time,city,value in cases:
   self.assertEqual(demo.sidebar_values(time)[city],value,f'{time}s: wrong original column')
  self.assertEqual(demo.sidebar_values(14.2),{'Budapest':85,'Győr':208,'Pécs':207,'Szeged':86,'Debrecen':192})
 def test_sidebar_does_not_assign_distances_between_origin_columns(self):
  for time in [.95,1.8,8.5,29.1,30.1]:
   self.assertIsNone(demo.sidebar_values(time),f'{time}s: mixed print columns shown as a complete readout')

if __name__=='__main__':unittest.main()
