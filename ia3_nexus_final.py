#!/usr/bin/env python3
# IA 3 // NEXUS 17K+ // RECOLECTA POR PAGINAS - Ivan + SatNOGS
import os, sys, subprocess, math, time, datetime, json
def ensure(pkg, imp=None):
    try:
        __import__(imp or pkg)
        return True
    except ImportError:
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "-q", pkg])
            return True
        except Exception as e:
            print(f"[IA3] ERROR instalando {pkg}: {e}")
            return False
for p,i in [("requests","requests"),("sgp4","sgp4"),("colorama","colorama")]:
    ensure(p,i)
try:
    from colorama import Fore, init
    init(autoreset=True)
except Exception:
    class D:
        def __getattr__(self, k): return ""
    Fore=D()
import requests
from sgp4.api import Satrec, jday
LAT, LON, ALT_KM = 19.4326, -99.1332, 2.24
MIN_ELEV = 10.0
LIMIT_SHOW = 50
def add_tle(name, l1, l2, seen, sats):
    try:
        if not (l1 and l2): return False
        l1=l1.strip(); l2=l2.strip()
        if not (l1.startswith("1 ") and l2.startswith("2 ")): return False
        norad=l1[2:7].strip()
        if norad in seen: return False
        seen.add(norad)
        sats.append((str(name)[:50], norad, Satrec.twoline2rv(l1, l2)))
        return True
    except Exception:
        return False
def collect_ivan(seen, sats):
    print(Fore.CYAN + "[IA3] Recolectando Ivan por paginas...")
    # Ivan: ?page=1&limit=100, seguimos hasta que venga vacio
    for page in range(1, 301):
        url=f"https://tle.ivanstanojevic.me/api/tle?page={page}&limit=100"
        try:
            r=requests.get(url, timeout=60, headers={"User-Agent":"Mozilla/5.0 IA3-Nexus/1.0"})
            r.raise_for_status()
            data=json.loads(r.text)
            if isinstance(data, dict):
                # puede venir como {member:[...]} o {data:[...]} o {results:[...]}
                data=data.get("member", data.get("data", data.get("results", [])))
            if not data:
                print(f"  Ivan pag {page}: vacio, fin Ivan")
                break
            n=0
            for it in data:
                if isinstance(it, dict):
                    if add_tle(it.get("name","SAT"), it.get("line1",""), it.get("line2",""), seen, sats): n+=1
            print(f"  Ivan pag {page}: +{n} | total {len(sats)}")
            if n==0: break
            time.sleep(0.2)
            if len(sats) >= 17000: break
        except Exception as e:
            print(Fore.YELLOW + f"  Ivan pag {page} fallo: {str(e)[:110]}")
            time.sleep(2)
            continue
def collect_satnogs(seen, sats):
    print(Fore.CYAN + "[IA3] Recolectando SatNOGS por paginas...")
    offset=0
    while offset < 30000:
        url=f"https://db.satnogs.org/api/tle/?format=json&limit=200&offset={offset}"
        try:
            r=requests.get(url, timeout=60, headers={"User-Agent":"Mozilla/5.0 IA3-Nexus/1.0"})
            r.raise_for_status()
            data=json.loads(r.text)
            results=data if isinstance(data, list) else data.get("results", [])
            if not results:
                print(f"  SatNOGS offset {offset}: vacio, fin")
                break
            n=0
            for it in results:
                if add_tle(it.get("tle0", f"NORAD {it.get('norad_cat_id','?')}"), it.get("tle_line_1",""), it.get("tle_line_2",""), seen, sats): n+=1
            print(f"  SatNOGS offset {offset}: +{n} | total {len(sats)}")
            offset+=200
            time.sleep(0.2)
            if len(sats) >= 17500: break
        except Exception as e:
            print(Fore.YELLOW + f"  SatNOGS offset {offset} fallo: {str(e)[:110]}")
            break
def download_all():
    seen=set(); sats=[]
    collect_ivan(seen, sats)
    if len(sats) < 12000:
        collect_satnogs(seen, sats)
    try:
        with open(os.path.expanduser("~/ia3_17k_cache.txt"), "w") as f:
            f.write(f"# IA3 cache {datetime.datetime.now()} total {len(sats)}\n")
            for name, norad, sat in sats:
                f.write(f"{name}|{norad}\n")
        print(f"[IA3] Cache guardado ~/ia3_17k_cache.txt total {len(sats)}")
    except Exception as e:
        print(f"  Cache fallo: {e}")
    return sats
def ecef_to_lla(x,y,z):
    a=6378.137; e2=0.00669437999014
    lon=math.atan2(y,x); p=math.hypot(x,y)
    lat=math.atan2(z, p*(1-e2))
    for _ in range(5):
        N=a/math.sqrt(1-e2*(math.sin(lat)**2)); h=p/math.cos(lat)-N
        lat=math.atan2(z, p*(1-e2*N/(N+h)))
    N=a/math.sqrt(1-e2*(math.sin(lat)**2)); h=p/math.cos(lat)-N
    return math.degrees(lat), math.degrees(lon), h
def look_angles(sat, jd, fr):
    try:
        e, r, v = sat.sgp4(jd, fr)
        if e!=0: return None
        latr=math.radians(LAT); lonr=math.radians(LON)
        N=6378.137/math.sqrt(1-0.00669437999014*(math.sin(latr)**2))
        ox=(N+ALT_KM)*math.cos(latr)*math.cos(lonr)
        oy=(N+ALT_KM)*math.cos(latr)*math.sin(lonr)
        oz=(N*(1-0.00669437999014)+ALT_KM)*math.sin(latr)
        T=(jd-2451545.0)/36525.0
        gmst=280.46061837+360.98564736629*(jd-2451545.0)+0.000387933*T*T - T**3/38710000.0
        gmst=math.radians(gmst % 360)
        x=r[0]*math.cos(gmst)+r[1]*math.sin(gmst)
        y=-r[0]*math.sin(gmst)+r[1]*math.cos(gmst)
        z=r[2]
        dx,dy,dz=x-ox,y-oy,z-oz
        slat,clat=math.sin(latr),math.cos(latr)
        slon,clon=math.sin(lonr),math.cos(lonr)
        e_=-slon*dx+clon*dy
        n_=-slat*clon*dx - slat*slon*dy + clat*dz
        u_=clat*clon*dx + clat*slon*dy + slat*dz
        rng=math.sqrt(e_**2+n_**2+u_**2)
        elev=math.degrees(math.asin(u_/rng)) if rng else -90
        az=math.degrees(math.atan2(e_,n_))%360
        slat2,slon2,alt2=ecef_to_lla(x,y,z)
        return elev,az,rng,slat2,slon2,alt2
    except Exception:
        return None
def main():
    os.system("clear")
    print(Fore.CYAN + "◣ IA 3 // NEXUS 17K+ // RECOLECTA POR PAGINAS ◥")
    sats=download_all()
    print(Fore.CYAN+f"[IA3] TOTAL CARGADO: {len(sats)} satelites")
    if not sats:
        print(Fore.RED+"Nada jalo. Pasame las ultimas 5 lineas de Ivan pag 1")
        return
    now=datetime.datetime.now(datetime.timezone.utc)
    jd,fr=jday(now.year,now.month,now.day,now.hour,now.minute,now.second+now.microsecond*1e-6)
    visibles=[]; t0=time.time()
    for name,norad,sat in sats:
        la=look_angles(sat,jd,fr)
        if la and la[0]>=MIN_ELEV:
            visibles.append((la[0],name,norad,la))
    visibles.sort(reverse=True, key=lambda x: x[0])
    print(Fore.GREEN+f"[IA3] SOBRE CDMX AHORA (>={MIN_ELEV} deg): {len(visibles)} | {time.time()-t0:.1f}s")
    print("-"*62)
    for elev,name,norad,la in visibles[:LIMIT_SHOW]:
        _,az,rng,slat,slon,alt=la
        print(f"{elev:6.1f} {az:6.1f} {rng:9.0f}  {name[:42]} [{norad}]")
    print(Fore.GREEN+"Listo IA 3. Eres dueno del codigo/catalogo, no de los satelites.")
if __name__=="__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n[IA3] Detenido.")
    except Exception as e:
        print(Fore.RED+f"[IA3] ERROR FATAL: {e}")
        import traceback; traceback.print_exc()
