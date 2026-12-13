imporrt csv
from pyproj import Transformer,Geod
out_name1='point_3857.csv'
out_name2='point_4548.csv'
header='point_id','name','type','lon','lat','x','y','source_epsg'
with open('point_12.csv','r',encording='UTF-8') as f,\
    open('point_3857.csv','w',encording='UTF-8') as f3857,\
    open('point_4548.csv','w',encording='UTF-8') as f4548:
    reader=csv.DictWriter(f)
    w3857=csv.DictWriter(f3857,fieldname=header)
    w4548=csv.DictWriter(f4548,fieldname=header)
    w3857.writeheader()
    w4548.writeheader()

    for row in reader:
        src_epsg=int(row['epsg'])
        lon=float(row['lon'])
        lat=float(row['lat'])
    t3857=Transformer.from_crs(src_epsg,3857,always_xy=True)
    t4548=Transformer.from_crs(src_epsg,4548,always_xy=True)
    x3857,y3857=t3857.transform(lon,lat)
    x4548,y4548=t4548.transform(lon,lat)

    base=('point_id'=row['point_id'],'name'=row['name'],'type'=row['type'],'lon'=row['lon'],'lat'=row['lat'],'source_epsg'=row['src_epsg'])
    row3857=base.copy()
    row3857['x']=f"{x3857:2f}"
    row3857['y']=f'{y3857:2f}'
    w3857.writerow(row3857)

    row4548=base.copy()
    row4548['x']=f'{x4548:2f}'
    row4548['y']=f"{y4548:2f}"
    w4548.writerow(row4548)
        
