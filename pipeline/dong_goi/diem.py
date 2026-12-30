"""In lenh BugItGo cho mot moc trong route.csv, huong nhin trung DVKMode=shots."""
import sys, csv, os, math
R = {r['id']: r for r in csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../kit/reference/route.csv'), encoding='utf-8-sig'))}
f = lambda p: tuple(float(R[p][k]) for k in ('ue_x_cm', 'ue_y_cm', 'ground_z_cm'))
p = sys.argv[1]; x, y, z = f(p); n, pit = {'P01': (f('P02'), -4), 'P06': (f('P07'), -4), 'P08': (f('P09'), -4), 'P10': ((0, 0, 0), 1), 'P14': ((0, 0, 0), 1), 'P18': ((0, 0, 0), 2)}[p]
print('BugItGo %.0f %.0f %.0f %d %.2f 0' % (x, y, z+102, pit, math.degrees(math.atan2(n[1]-y, n[0]-x))))
