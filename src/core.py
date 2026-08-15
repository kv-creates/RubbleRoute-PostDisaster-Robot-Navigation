import csv
def run(root):
 cells=[('A1',1,.1),('A2',2,.2),('B1',1,.7),('B2',3,.3),('C1',2,.8),('C2',1,.2)];rows=[]
 for cell,distance,uncertainty in cells:rows.append({'cell':cell,'travel_cost':distance,'terrain_uncertainty':uncertainty,'risk_score':round(distance*(1+uncertainty*3),2),'decision':'INSPECT' if uncertainty<.6 else 'AVOID'})
 p=root/'artifacts/navigation_plan.csv';p.parent.mkdir(exist_ok=True)
 with p.open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
 return p
