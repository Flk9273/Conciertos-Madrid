"""Regenera el ICS con el conjunto de conciertos editado/verificado en events.json."""
import json
from datetime import datetime, date, timedelta, timezone
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
p=ROOT/'outputs/events.json'; data=json.loads(p.read_text())
today=date.today(); end=today+timedelta(days=120)
# Excluye eventos de Navidad y Reyes, y mantiene la ventana móvil sin duplicados.
holiday_terms=('christmas','navidad','noche de reyes','reyes magos','pre-uvas','santos inocentes','fin de año','nochebuena','año nuevo')
excluded_ids={'matina-20261218','gospel-20261220'}
def is_holiday(e):
 text=' '.join((e.get('artist',''),e.get('source',''))).casefold()
 return e.get('id') in excluded_ids or 'navidadmadrid.com' in text or any(term in text for term in holiday_terms)
seen=set(); items=[]
for e in data['events']:
 d=date.fromisoformat(e['date']); key=(e['artist'].casefold(),e['date'],e['venue'].casefold())
 if today<=d<=end and key not in seen and not is_holiday(e): items.append(e); seen.add(key)
data['events']=items; data['updated']=today.isoformat(); p.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
def fold(line, limit=75):
 out=[]; cur=''
 for ch in line:
  if len((cur+ch).encode('utf-8'))>limit: out.append(cur); cur=' '+ch
  else: cur+=ch
 out.append(cur); return '\r\n'.join(out)
def esc(s): return str(s).replace('\\','\\\\').replace(';','\\;').replace(',','\\,').replace('\n','\\n')
now=datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ'); lines=['BEGIN:VCALENDAR','VERSION:2.0','PRODID:-//Madrid en vivo//Agenda conciertos//ES','CALSCALE:GREGORIAN','METHOD:PUBLISH','X-WR-CALNAME:Madrid en vivo','X-WR-TIMEZONE:Europe/Madrid']
for e in items:
 d=date.fromisoformat(e['date']); lines+=['BEGIN:VEVENT','UID:'+e['id']+'@madridenvivo','DTSTAMP:'+now]
 if e.get('time'):
  dt=datetime.fromisoformat(e['date']+'T'+e['time']).replace(tzinfo=__import__('zoneinfo').ZoneInfo('Europe/Madrid')); lines+=['DTSTART:'+dt.strftime('%Y%m%dT%H%M%S'),'DTEND:'+ (dt+timedelta(hours=2)).strftime('%Y%m%dT%H%M%S'),'X-WR-TIMEZONE:Europe/Madrid']
 else: lines+=['DTSTART;VALUE=DATE:'+d.strftime('%Y%m%d'),'DTEND;VALUE=DATE:'+(d+timedelta(days=1)).strftime('%Y%m%d')]
 lines+=['SUMMARY:'+esc(e['artist']),'LOCATION:'+esc(e['venue']+', Madrid'),'DESCRIPTION:'+esc(e.get('genre','')+' · '+e.get('source','')),'END:VEVENT']
lines+=['END:VCALENDAR']; (ROOT/'outputs/calendar.ics').write_bytes(('\r\n'.join(fold(x) for x in lines)+'\r\n').encode('utf-8'))
