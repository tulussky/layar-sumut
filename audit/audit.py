"""Jalankan dengan Python 3 dan GDAL/OGR. Argumen: folder proyek dan folder hasil."""
import sys,json,csv,itertools,collections
from pathlib import Path
from osgeo import ogr,osr,gdal
from datetime import date
root,out=map(Path,sys.argv[1:3])
out.mkdir(exist_ok=True,parents=True)
def read(f): return json.loads((root/f).read_text())
def js(f): return json.loads((root/f).read_text().split('=',1)[1].strip().rstrip(';'))
def geom(f):return ogr.CreateGeometryFromJson(json.dumps(f['geometry']))
records=read('data.json')['records']
fields='id name chain region province address latitude longitude source_url coordinate_method source_level checked_on'.split()
districts={f['properties']['name']:geom(f) for f in read('Batas_Kabupaten_Kota_Sumatera_Utara.geojson')['features']}
province=geom(js('batas.js'))
geo={f['properties']['id']:f for f in read('data.geojson')['features']}
with next(root.glob('*.csv')).open(encoding='utf-8-sig') as f: cs={r['name']:r for r in csv.DictReader(f)}
sr_geo=osr.SpatialReference();sr_geo.ImportFromEPSG(4326)
sr_m=osr.SpatialReference();sr_m.ImportFromEPSG(32647)
for sr in [sr_geo,sr_m]: sr.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER)
utm=osr.CoordinateTransformation(sr_geo,sr_m)
pts=[]
for r in records:
 x,y=r['longitude'],r['latitude'];pt=ogr.Geometry(ogr.wkbPoint);pt.AddPoint_2D(x,y)
 hits=[k for k,g in districts.items() if g.Intersects(pt)]
 feat=geo[r['id']]; row=cs[r['name']]
 geo_ok=feat['geometry']['coordinates']==[x,y] and all(feat['properties'].get(k)==v for k,v in r.items())
 csv_ok=all((float(row[k])==r[k] if k in ['latitude','longitude'] else row[k]==r[k]) for k in row)
 mapped=pt.Clone();mapped.Transform(utm)
 boundary=districts[r['region']].GetBoundary();boundary.Transform(utm)
 pts.append(dict(jarak_batas_m=round(mapped.Distance(boundary),1),nama=r['name'],wilayah=r['region'],hasil_overlay=' | '.join(hits),cocok=hits==[r['region']],di_provinsi=bool(province.Contains(pt)),geojson_cocok=geo_ok,csv_cocok=csv_ok,lengkap=sum(str(r.get(k,'')).strip()!='' for k in fields),jaringan=r['chain'],lintang=y,bujur=x,sumber=r['source_level']))
with (out/'audit_cabang.csv').open('w',newline='',encoding='utf-8-sig') as f:
 w=csv.DictWriter(f,pts[0].keys());w.writeheader();w.writerows(pts)
# Proyeksi equal-area untuk luas overlay, urutan koordinat bujur-lintang.
a,b=osr.SpatialReference(),osr.SpatialReference()
a.ImportFromEPSG(4326);b.ImportFromEPSG(6933)
for sr in [a,b]: sr.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER)
tr=osr.CoordinateTransformation(a,b)
def projected(g):
 h=g.Clone();h.Transform(tr);return h if h.IsValid() else h.MakeValid()
pg={k:projected(g) for k,g in districts.items()}
over=[]
for (k,g),(l,h) in itertools.combinations(pg.items(),2):
 if g.Intersects(h):
  ix=g.Intersection(h)
  if ix.GetDimension()==2 and ix.GetArea()>1:over.append([k,l,ix.GetArea()])
with (out/'overlap.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['wilayah_1','wilayah_2','luas_m2']);w.writerows(sorted(over,key=lambda r:-r[2]))
labs=sorted(set(p['wilayah'] for p in pts)|set(p['hasil_overlay'] for p in pts))
mat=[[sum(p['wilayah']==c and p['hasil_overlay']==r for p in pts) for c in labs]for r in labs]
print(json.dumps(dict(records=len(pts),fields=fields,js=js('data.js')==read('data.json'),kabjs=js('batas_kabkota.js')==read('Batas_Kabupaten_Kota_Sumatera_Utara.geojson'),invalid=[k for k,g in districts.items() if not g.IsValid()],over=len(over),top=sorted(over,key=lambda r:-r[2])[:3],labels=labs,mat=mat,rows=pts,unique=[len(set(a[k] for a in records)) for k in ['id','name']],unique_pos=len(set((a['latitude'],a['longitude']) for a in records)),domain=sum(-90<=r['latitude']<=90 and -180<=r['longitude']<=180 and r['source_url'].startswith('https://') and r['checked_on']=='2026-11-19' for r in records)),ensure_ascii=False))
