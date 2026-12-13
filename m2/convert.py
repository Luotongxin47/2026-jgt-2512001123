imporrt csv
from pyproj import Transformer,Geod
out_name1='point_3857.csv'
out_name2='point_4548.csv'
header='point_id','name','type','lon','lat','x','y','source_epsg'
with open('point_12.csv','r',encording='UTF-8') as f,\
    open('point_3857.csv','w',encording='UTF-8') as f3857,\
    open('point_4548.csv','w',encording='UTF-8') as f4548:
    reader=csv.DictWriter(f)
    

