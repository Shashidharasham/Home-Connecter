from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
import sqlite3, json, time, math, os
from pathlib import Path
from urllib.parse import urlparse
ROOT=Path(__file__).resolve().parent
DB=ROOT/'homeconnect.db'
CAT={'Plumbing':['Tap Repair','Pipe Leakage','Drain Cleaning','Toilet Repair','Water Tank Repair'],'Electrical':['Switch Repair','Fan Installation','Wiring Repair','Light Installation'],'Carpentry':['Door Repair','Furniture Assembly','Lock Repair','Cabinet Repair'],'Home Appliances':['AC Service','Fridge Repair','Washing Machine Repair','Microwave Repair'],'Cleaning':['Home Cleaning','Bathroom Cleaning','Kitchen Cleaning','Sofa Cleaning'],'Painting':['Wall Painting','Touch Up','Exterior Painting'],'Construction':['Masonry','Tile Repair','Waterproofing','Renovation'],'Other Services':['Handyman','Pest Control','Gardening']}
DEFAULT={'REGISTRATION_FEE':10,'COMMISSION_PERCENTAGE':15,'INITIAL_MEMBERSHIP_ORDER_THRESHOLD':50,'MEMBERSHIP_FEE':499,'RECURRING_MEMBERSHIP_ORDER_THRESHOLD':150,'JOB_REQUEST_TIMEOUT_SECONDS':30,'DEFAULT_SEARCH_RADIUS_KM':5}
def connect():
 c=sqlite3.connect(DB,timeout=15);c.row_factory=sqlite3.Row;return c
def init():
 with connect() as c:
  c.executescript('''CREATE TABLE IF NOT EXISTS workers(id INTEGER PRIMARY KEY,name TEXT,category TEXT,lat REAL,lon REAL,rating REAL,orders INTEGER,cycle INTEGER,renewed INTEGER DEFAULT 0,online INTEGER DEFAULT 1,approved INTEGER DEFAULT 1,suspended INTEGER DEFAULT 0,paid INTEGER DEFAULT 1,available INTEGER DEFAULT 1,membership TEXT DEFAULT 'ACTIVE',gross INTEGER DEFAULT 0,commission INTEGER DEFAULT 0,net INTEGER DEFAULT 0);
CREATE TABLE IF NOT EXISTS bookings(id INTEGER PRIMARY KEY,service TEXT,category TEXT,description TEXT,address TEXT,schedule TEXT,radius REAL,status TEXT,worker INTEGER,amount INTEGER DEFAULT 0,fee INTEGER DEFAULT 0,net INTEGER DEFAULT 0,created REAL);
CREATE TABLE IF NOT EXISTS requests(booking INTEGER,worker INTEGER,status TEXT,expires REAL,distance REAL,PRIMARY KEY(booking,worker));
CREATE TABLE IF NOT EXISTS settings(key TEXT PRIMARY KEY,value REAL);
CREATE TABLE IF NOT EXISTS history(id INTEGER PRIMARY KEY,booking INTEGER,status TEXT,created REAL);
CREATE TABLE IF NOT EXISTS payments(id INTEGER PRIMARY KEY,worker INTEGER,booking INTEGER,kind TEXT,amount INTEGER);
CREATE TABLE IF NOT EXISTS reviews(booking INTEGER PRIMARY KEY,worker INTEGER,rating INTEGER,comment TEXT);
CREATE TABLE IF NOT EXISTS tickets(id INTEGER PRIMARY KEY,role TEXT,message TEXT,status TEXT DEFAULT 'OPEN');''')
  for k,v in DEFAULT.items():c.execute('INSERT OR IGNORE INTO settings VALUES(?,?)',(k,v))
  if not c.execute('SELECT 1 FROM workers').fetchone():
   for i,(n,cat,dist,rating,orders) in enumerate([('Kumar Plumbing','Plumbing',1.2,4.8,37),('Ravi Pipe Solutions','Plumbing',2,4.9,49),('Mani Sanitary Works','Plumbing',3.1,4.7,62),('Suresh Handyman','Plumbing',8.7,4.6,25),('Amit Sparks','Electrical',.9,4.9,42),('Deepak Woodcraft','Carpentry',2.1,4.8,31),('Rajesh AC & Fridge','Home Appliances',.6,4.7,55),('Sunil Deep Clean','Cleaning',1.4,4.9,88),('Prakash Paints','Painting',2.3,4.7,10),('BuildRight','Construction',3.4,4.6,12),('Local Handyman','Other Services',2.8,4.8,20)],1):
    c.execute('INSERT INTO workers(id,name,category,lat,lon,rating,orders,cycle,renewed) VALUES(?,?,?,?,?,?,?,?,?)',(i,n,cat,12.9716+dist/111.1949,77.5946,rating,orders,orders if orders<50 else orders-50,int(orders>=50)))
    c.execute('INSERT INTO payments(worker,kind,amount) VALUES(?,?,?)',(i,'REGISTRATION',1000))
def rows(c,q,args=()):return [dict(r) for r in c.execute(q,args)]
def settings(c):return {r['key']:r['value'] for r in c.execute('SELECT * FROM settings')}
def distance(w):
 a=math.radians(w['lat']-12.9716);b=math.radians(w['lon']-77.5946);h=math.sin(a/2)**2+math.cos(math.radians(12.9716))*math.cos(math.radians(w['lat']))*math.sin(b/2)**2;return round(6371*2*math.asin(math.sqrt(h)),1)
def audit(c,b,s):c.execute('INSERT INTO history(booking,status,created) VALUES(?,?,?)',(b,s,time.time()))
def expire(c):
 c.execute("UPDATE requests SET status='EXPIRED' WHERE status='PENDING' AND expires<=?",(time.time(),));c.execute("UPDATE bookings SET status='UNASSIGNED' WHERE status='SEARCHING' AND NOT EXISTS(SELECT 1 FROM requests WHERE booking=bookings.id AND status='PENDING')")
def action(c,d):
 s=settings(c);op=d['op'];b=int(d.get('booking',0));w=int(d.get('worker',0));now=time.time()
 if op=='book':
  cat=next((k for k,v in CAT.items() if d['service'] in v),None);assert cat,'Unknown service';radius=float(d['radius']);assert 3<=radius<=15,'Invalid radius';assert d['address'].strip() and d['description'].strip(),'Address and description required'
  b=c.execute('INSERT INTO bookings(service,category,description,address,schedule,radius,status,created) VALUES(?,?,?,?,?,?,?,?)',(d['service'],cat,d['description'],d['address'],d.get('schedule',''),radius,'SEARCHING',now)).lastrowid;audit(c,b,'SEARCHING')
  for x in rows(c,"SELECT * FROM workers WHERE category=? AND online=1 AND available=1 AND approved=1 AND suspended=0 AND paid=1 AND membership='ACTIVE'",(cat,)):
   dist=distance(x)
   if dist<=radius:c.execute('INSERT INTO requests VALUES(?,?,?,?,?)',(b,x['id'],'PENDING',now+s['JOB_REQUEST_TIMEOUT_SECONDS'],dist))
  expire(c);return {'booking':b}
 if op=='accept':
  bk=c.execute('SELECT * FROM bookings WHERE id=?',(b,)).fetchone();assert bk and bk['status']=='SEARCHING','Job already assigned or expired';r=c.execute("SELECT * FROM requests WHERE booking=? AND worker=? AND status='PENDING' AND expires>?",(b,w,now)).fetchone();assert r,'Request expired or unavailable';x=c.execute('SELECT * FROM workers WHERE id=?',(w,)).fetchone();assert x and x['available'] and x['online'] and x['approved'] and not x['suspended'] and x['paid'] and x['membership']=='ACTIVE','Worker not eligible';c.execute("UPDATE bookings SET worker=?,status='ASSIGNED' WHERE id=?",(w,b));c.execute("UPDATE requests SET status=CASE WHEN worker=? THEN 'ACCEPTED' ELSE 'LOST' END WHERE booking=? AND status='PENDING'",(w,b));c.execute('UPDATE workers SET available=0 WHERE id=?',(w,));audit(c,b,'ASSIGNED')
 elif op=='advance':
  bk=c.execute('SELECT * FROM bookings WHERE id=? AND worker=?',(b,w)).fetchone();assert bk,'Not assigned to worker';steps={'ASSIGNED':'WORKER_ON_THE_WAY','WORKER_ON_THE_WAY':'ARRIVED','ARRIVED':'IN_PROGRESS','IN_PROGRESS':'COMPLETED'};n=steps.get(bk['status']);assert n,'Invalid transition'
  if n=='COMPLETED':
   amount=round(float(d['amount'])*100);assert 0<amount<=100000000,'Invalid invoice';fee=round(amount*s['COMMISSION_PERCENTAGE']/100);net=amount-fee;c.execute('UPDATE bookings SET amount=?,fee=?,net=? WHERE id=?',(amount,fee,net,b));c.execute("INSERT INTO payments(worker,booking,kind,amount) VALUES(?,?, 'SERVICE',?)",(w,b,amount));c.execute('UPDATE workers SET orders=orders+1,cycle=cycle+1,gross=gross+?,commission=commission+?,net=net+?,available=1 WHERE id=?',(amount,fee,net,w));x=c.execute('SELECT * FROM workers WHERE id=?',(w,)).fetchone();threshold=s['RECURRING_MEMBERSHIP_ORDER_THRESHOLD' if x['renewed'] else 'INITIAL_MEMBERSHIP_ORDER_THRESHOLD'];
   if x['cycle']>=threshold:c.execute("UPDATE workers SET membership='DUE' WHERE id=?",(w,))
  c.execute('UPDATE bookings SET status=? WHERE id=?',(n,b));audit(c,b,n)
 elif op=='cancel':
  bk=c.execute('SELECT * FROM bookings WHERE id=?',(b,)).fetchone();assert bk and bk['status'] not in ('COMPLETED','CANCELLED'),'Cannot cancel';assert d.get('reason','').strip(),'Reason required';c.execute("UPDATE bookings SET status='CANCELLED' WHERE id=?",(b,));c.execute("UPDATE requests SET status='CANCELLED' WHERE booking=? AND status='PENDING'",(b,));c.execute('UPDATE workers SET available=1 WHERE id=?',(bk['worker'],));audit(c,b,'CANCELLED: '+d['reason'])
 elif op=='renew':
  assert c.execute("SELECT 1 FROM workers WHERE id=? AND membership='DUE'",(w,)).fetchone(),'Membership not due';c.execute("UPDATE workers SET membership='ACTIVE',renewed=1,cycle=0 WHERE id=?",(w,));c.execute("INSERT INTO payments(worker,kind,amount) VALUES(?,'MEMBERSHIP',?)",(w,round(s['MEMBERSHIP_FEE']*100)))
 elif op=='toggle':c.execute('UPDATE workers SET online=1-online WHERE id=?',(w,))
 elif op=='govern':
  field=d['field'];assert field in ('approved','suspended'),'Invalid field';c.execute(f'UPDATE workers SET {field}=1-{field} WHERE id=?',(w,))
 elif op=='setting':
  k=d['key'];v=float(d['value']);assert k in DEFAULT and math.isfinite(v) and v>0,'Invalid setting';assert k!='COMMISSION_PERCENTAGE' or v<=100,'Commission must be <=100';assert k!='DEFAULT_SEARCH_RADIUS_KM' or 3<=v<=15,'Radius must be 3–15';c.execute('UPDATE settings SET value=? WHERE key=?',(v,k))
 elif op=='review':
  bk=c.execute("SELECT * FROM bookings WHERE id=? AND status='COMPLETED'",(b,)).fetchone();rating=int(d['rating']);assert bk and 1<=rating<=5,'Invalid review';c.execute('INSERT INTO reviews VALUES(?,?,?,?)',(b,bk['worker'],rating,d.get('comment','')));c.execute('UPDATE workers SET rating=(SELECT AVG(rating) FROM reviews WHERE worker=?) WHERE id=?',(bk['worker'],bk['worker']))
 elif op=='ticket':
  assert d['message'].strip(),'Message required';c.execute('INSERT INTO tickets(role,message) VALUES(?,?)',(d['role'],d['message']))
 elif op=='resolve':c.execute("UPDATE tickets SET status='RESOLVED' WHERE id=?",(int(d['id']),))
 else:raise ValueError('Unknown action')
 return {'ok':True}
class Handler(SimpleHTTPRequestHandler):
 def __init__(self,*a,**kw):super().__init__(*a,directory=str(ROOT/'static'),**kw)
 def reply(self,data,status=200):
  raw=json.dumps(data).encode();self.send_response(status);self.send_header('Content-Type','application/json');self.send_header('Content-Length',str(len(raw)));self.send_header('Cache-Control','no-store');self.end_headers();self.wfile.write(raw)
 def do_GET(self):
  if urlparse(self.path).path=='/api/state':
   with connect() as c:
    expire(c);self.reply(dict(catalog=CAT,workers=rows(c,'SELECT * FROM workers'),bookings=rows(c,'SELECT * FROM bookings ORDER BY id DESC'),requests=rows(c,'SELECT * FROM requests ORDER BY distance'),settings=settings(c),payments=rows(c,'SELECT * FROM payments'),tickets=rows(c,'SELECT * FROM tickets ORDER BY id DESC'),reviews=rows(c,'SELECT * FROM reviews'),now=time.time()))
  else:super().do_GET()
 def do_POST(self):
  if self.path!='/api/action':return self.reply({'error':'Not found'},404)
  try:
   d=json.loads(self.rfile.read(int(self.headers['Content-Length']))); 
   with connect() as c:
    c.execute('BEGIN IMMEDIATE');expire(c);result=action(c,d)
   self.reply(result)
  except Exception as e:self.reply({'error':str(e)},400)
if __name__=='__main__':
 init();print('HomeConnect: http://localhost:8000');ThreadingHTTPServer(('127.0.0.1',8000),Handler).serve_forever()
