import hmac, hashlib, requests, string, random, json, time
import os, sys, urllib3
from datetime import datetime, timezone
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad
from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import PlainTextResponse
from pydantic import BaseModel

urllib3.disable_warnings()

# ═══════════════════════════════════════════════════════════════
#  BoT (Bio Update API)
# ═══════════════════════════════════════════════════════════════
class BoT:
    K = b'Yg&tc%DEuh6%Zc^8'
    V = b'6oyZDr22E3ychjM%'

    @staticmethod
    def vr(n):
        d = []
        while True:
            b = n & 0x7F
            n >>= 7
            if n: b |= 0x80
            d.append(b)
            if not n: break
        return bytes(d)

    @staticmethod
    def pb(F):
        p = bytearray()
        for f, v in F.items():
            if isinstance(v, bool):
                p.extend(BoT.vr((f << 3) | 0)); p.extend(BoT.vr(1 if v else 0))
            elif isinstance(v, int):
                p.extend(BoT.vr((f << 3) | 0)); p.extend(BoT.vr(v))
            elif isinstance(v, str):
                d = v.encode(); p.extend(BoT.vr((f << 3) | 2)); p.extend(BoT.vr(len(d))); p.extend(d)
            elif isinstance(v, (bytes, bytearray)):
                d = bytes(v); p.extend(BoT.vr((f << 3) | 2)); p.extend(BoT.vr(len(d))); p.extend(d)
        return bytes(p)

    @staticmethod
    def enc(p):
        pl = 16 - (len(p) % 16)
        return AES.new(BoT.K, AES.MODE_CBC, BoT.V).encrypt(p + bytes([pl]*pl))

    @staticmethod
    def encrypt_bio(bio):
        f = {2: 17, 8: bio, 9: 1}
        raw = BoT.pb(f)
        return " ".join(f"{b:02X}" for b in BoT.enc(raw))

    @staticmethod
    def send_api(hex_data, token):
        H = {"User-Agent": "UnityPlayer/2018.4.12f1 (UnityWebRequest/1.0, libcurl/8.5.0-DEV)", "Accept": "*/*", "Accept-Encoding": "deflate, gzip", "X-GA-SV": str(int(time.time())), "Authorization": f"Bearer {token}", "X-GA": "v1 1", "ReleaseVersion": "OB55", "Content-Type": "application/x-www-form-urlencoded", "X-Unity-Version": "2018.4.12f1"}
        try:
            r = requests.post("https://clientbp.ppmainecoonghj.com/UpdateSocialBasicInfo", headers=H, data=bytes.fromhex(hex_data.replace(" ", "")), timeout=15, verify=True)
            return r.status_code, r.text
        except Exception as e:
            return 500, str(e)

# ═══════════════════════════════════════════════════════════════
#  FOYSAL CORE LOGIC
# ═══════════════════════════════════════════════════════════════
DEVICE_PROFILES = [
    {"device":"SM-S918B","carrier":"Jio","city":"Mumbai","gpu":"Adreno 740"},
    {"device":"SM-S908B","carrier":"Airtel","city":"Delhi","gpu":"Adreno 730"},
    {"device":"iPhone 15 Pro Max","carrier":"Jio","city":"Dehradun","gpu":"Apple A17"}
]
ANDROID_VERSIONS = ["11","12","13","14"]
LANGUAGES = ["en","hi","id","th","ar","bn","ur","pt"]

def random_device_info():
    p = random.choice(DEVICE_PROFILES)
    return {**p, "android_version": random.choice(ANDROID_VERSIONS), "lang": random.choice(LANGUAGES)}

PASSWORD_PREFIX = "FOYSAL_VAI_YT_OFFICIAL_BD_"
_SUP = {'0':'\u2070','1':'\u00B9','2':'\u00B2','3':'\u00B3','4':'\u2074','5':'\u2075','6':'\u2076','7':'\u2077','8':'\u2078','9':'\u2079'}
_FOYSAL_STYLIZED = "FOYSAL"

def _make_FOYSAL_name(seed_digits=None):
    if seed_digits is None:
        seed_digits = ''.join(random.choice(string.digits) for _ in range(6))
    suffix = ''.join(_SUP[d] for d in seed_digits)
    return _FOYSAL_STYLIZED + suffix

def generate_M4MU_password():
    return f"{PASSWORD_PREFIX}{''.join(random.choice(string.ascii_letters+string.digits) for _ in range(8))}"

FALLBACK_APP_VERSION     = "1.134.14"
FALLBACK_RELEASE_VERSION = "OB55"
LOGIN_HOST               = "loginbp.ppmainecoonghj.com"
FALLBACK_LOGIN_URL       = f"https://{LOGIN_HOST}"
FALLBACK_GOP_URL         = "https://100067.connect.garena.com"

AES_KEY   = bytes([89,103,38,116,99,37,68,69,117,104,54,37,90,99,94,56])
AES_IV    = bytes([54,111,121,90,68,114,50,50,69,51,121,99,104,106,77,37])
KEYSTREAM = bytes([0x30,0x30,0x30,0x32,0x30,0x31,0x37,0x30,0x30,0x30,0x30,0x30,0x32,0x30,0x31,0x37,0x30,0x30,0x30,0x30,0x30,0x32,0x30,0x31,0x37,0x30,0x30,0x30,0x30,0x30,0x32,0x30])
HEX_KEY  = "2ee44819e9b4598845141067b281621874d0d5d7af9d8f7e00c1e54715b7d1e3"
API_KEY  = HEX_KEY.encode()

GGRE_RAW = bytes.fromhex("47475245010101006d020000b260ee08e1f86b4c57f9c70f86bba26ed5d1436bcf52e142db3249d905eded757764991ca31a8373cdd26eab91b80f3f1f6f262f4f10b895d7b6937ddba30a27197453890e9da49373f736c679b8254e2f8e1623e91084a5fdd5374fe478ff99e010834553fddeb0bec4018d142e49df9bb236675b67e852f92a43586f7a7d4d0d7a197a1d4da32714dab4d069ad53214e2c33b3877420a12459738c4c619cbd815fa878bbd104776bb3e1ac7818d5397b04a666ac57f682763ff2df31bc2f846ddc7904f3dce1bda0c4b01f9698e9166f98c84f92640abe3f6317834a42e5c12573b46842c1a6ea8fe6ca9c006dca48a2087e1f983dfb5692771e4a0b15b337ad669b1d08b40862b176bace5331b49a767375b1a8469012aa70a67b55fe71b72478201d0b3ac7269c064c960361e92ee7ba8a42cc6b582bf9b965fb388fa9172ad44c4b073ac23c02080a6bcd106b691ffdf4c7cf71e42f2063fcf196e9bddc5e85be1fe5048eb1b31b460efbb46d76195eef9904c4cba326f2e17ff51fec17dd965aa06dadd4ab07d6966e4a7c38e8afd66dfde56c872bb87516a8f7313c797e4d80e5ad4a5f7afad95c1e0449254adae052e71a3fb98399f93ab30848e0d23252dd45e6fd41bc5fa7303dfb846a8fd713a0032a0b0ae96dfba1bbe41d20abd8099e2cb7fccc329d25bd153029139ef05d090a5093ea557693c0a8d491395b8a23ca844b3887dd5dfc29ac06f4b9be87883a793211b973465e2644c4f5de02b8ab01571401203fc2740423826858cc6da0194c195d27aac4ec4b9d23d506c1501d06440aca3fc180926d75d4a004d3dff21eb4ea1e8c86e6c9627248eff953e1d192d5c8efc006a7e512388ef2ebdb72ee3ad42d719f28e8f994e12ebf4c79f2ffe3abd7408ccd2236a7b89b2606247a732c10c4")
REGION_LANG = {"ME":"ar","IND":"hi","ID":"id","VN":"vi","TH":"th","BD":"bn","PK":"ur","TW":"zh","RU":"ru","SAC":"es","BR":"pt","NA":"pt","SG":"pt","US":"pt"}
REGION_ALIASES = {"IND": ["IND","IN"], "BD": ["BD"], "ID": ["ID"], "PK": ["PK"], "ME": ["ME"], "VN": ["VN"], "TH": ["TH"], "TW": ["TW"], "RU": ["RU"], "SAC": ["SAC"]}

def enc_varint(n):
    if n < 0: n &= 0xFFFFFFFFFFFFFFFF
    out = bytearray()
    while True:
        b = n & 0x7F; n >>= 7
        if n: b |= 0x80
        out.append(b)
        if not n: break
    return bytes(out)

def create_proto(fields):
    pkt = bytearray()
    for f, v in fields.items():
        f = int(f)
        if isinstance(v, dict):
            b = create_proto(v); pkt += enc_varint((f<<3)|2) + enc_varint(len(b)) + b
        elif isinstance(v, bool): pkt += enc_varint((f<<3)|0) + enc_varint(int(v))
        elif isinstance(v, int): pkt += enc_varint((f<<3)|0) + enc_varint(v)
        elif isinstance(v, str):
            b = v.encode(); pkt += enc_varint((f<<3)|2) + enc_varint(len(b)) + b
        elif isinstance(v, (bytes, bytearray)): pkt += enc_varint((f<<3)|2) + enc_varint(len(v)) + bytes(v)
    return bytes(pkt)

def dec_varint(data, off):
    r = 0; s = 0
    while off < len(data):
        b = data[off]; r |= (b & 0x7F) << s; off += 1
        if not (b & 0x80): return r, off
        s += 7
    return None, off

def dec_proto(data):
    out = {}; off = 0
    while off < len(data):
        h, off = dec_varint(data, off)
        if h is None: break
        fn, wt = h >> 3, h & 7
        if wt == 0:
            v, off = dec_varint(data, off)
            if v is not None: out[fn] = v
        elif wt == 2:
            ln, off = dec_varint(data, off)
            if ln is None or off + ln > len(data): break
            val = data[off:off+ln]; off += ln
            try:
                s = val.decode("utf-8"); out[fn] = s if s else val.hex()
            except UnicodeDecodeError:
                n = dec_proto(val); out[fn] = n if n else val.hex()
        elif wt == 1: off += 8
        elif wt == 5: off += 4
        else: break
    return out

def _enc_proto_std(fields):
    out = b""
    for f in sorted(int(k) for k in fields.keys()):
        v = fields[f] if f in fields else fields[str(f)]
        if isinstance(v, bool): out += enc_varint((f<<3)|0) + enc_varint(int(v))
        elif isinstance(v, int): out += enc_varint((f<<3)|0) + enc_varint(v)
        elif isinstance(v, (str, bytes)):
            if isinstance(v, str): v = v.encode()
            out += enc_varint((f<<3)|2) + enc_varint(len(v)) + v
    return out

def _extract_raw_fields(data):
    r = {}; off = 0; n = len(data)
    while off < n:
        h, off = dec_varint(data, off)
        if h is None: break
        fn, wt = h >> 3, h & 7
        if wt == 0:
            v, off = dec_varint(data, off)
            if v is not None: r[fn] = v
        elif wt == 2:
            ln, off = dec_varint(data, off)
            if ln is None or off + ln > n: break
            r[fn] = bytes(data[off:off+ln]); off += ln
        elif wt == 1: off += 8
        elif wt == 5: off += 4
        else: break
    return r

def get_server_time():
    try:
        r = requests.head("https://www.google.com", timeout=3)
        sd = r.headers.get('Date')
        if sd:
            dt = datetime.strptime(sd, "%a, %d %b %Y %H:%M:%S GMT").replace(tzinfo=timezone.utc)
            return int(dt.timestamp()), dt.strftime("%Y-%m-%d %H:%M:%S")
    except Exception: pass
    return int(time.time()), time.strftime("%Y-%m-%d %H:%M:%S")

def encrypt_aes(hex_data):
    return AES.new(AES_KEY, AES.MODE_CBC, AES_IV).encrypt(pad(bytes.fromhex(hex_data), 16)).hex()

async def version_config(region):
    appv = FALLBACK_APP_VERSION
    return (FALLBACK_RELEASE_VERSION, appv, FALLBACK_LOGIN_URL, FALLBACK_GOP_URL, appv)

async def register_account(password, gop_url, app_version, tag="?"):
    payload = json.dumps({"app_id":100067,"client_type":2,"password":password,"source":2}, separators=(',',':'))
    sig = hmac.new(API_KEY, payload.encode(), hashlib.sha256).hexdigest()
    hdrs = {"User-Agent": f"GarenaMSDK/4.0.44(SM-E135F ;Android 14;en;GB;app {app_version} 2019118525;)", "Authorization": f"Signature {sig}", "Accept": "application/json", "Content-Type": "application/json; charset=utf-8"}
    for _ in range(3):
        try:
            async with aiohttp.ClientSession() as s:
                async with s.post(f"{gop_url}/api/v2/oauth/guest:register", headers=hdrs, data=payload, ssl=False, timeout=aiohttp.ClientTimeout(total=15)) as r:
                    d = await r.json(content_type=None)
                    if d.get("code") == 0: return d["data"]["uid"]
                    await asyncio.sleep(3)
        except Exception:
            await asyncio.sleep(3)
    return None

async def grant_token(uid, password, gop_url, app_version, tag="?"):
    payload = json.dumps({"client_id":100067,"client_secret":HEX_KEY,"client_type":2,"device_id":f"02-{uuid.uuid4()}","password":password,"response_type":"token","uid":int(uid)}, separators=(',',':'))
    sig = hmac.new(API_KEY, payload.encode(), hashlib.sha256).hexdigest()
    hdrs = {"User-Agent": f"GarenaMSDK/4.0.44(SM-E135F ;Android 14;en;GB;app {app_version} 2019118525;)", "Authorization": f"Signature {sig}", "Accept": "application/json", "Content-Type": "application/json; charset=utf-8"}
    for _ in range(3):
        try:
            async with aiohttp.ClientSession() as s:
                async with s.post(f"{gop_url}/api/v2/oauth/guest/token:grant", headers=hdrs, data=payload, ssl=False, timeout=aiohttp.ClientTimeout(total=15)) as r:
                    d = await r.json(content_type=None)
                    if d.get("code") == 0: return d["data"]
                    await asyncio.sleep(2.0)
        except Exception:
            await asyncio.sleep(2.0)
    return None

def PyL(access_token, open_id, server_time_str, region="BD"):
    P = {3:server_time_str, 4:"free fire", 5:1, 7:FALLBACK_APP_VERSION, 8:"Android OS 14", 9:"Handheld", 10:"Grameenphone", 11:"CarrierDataNetwork", 12:1666, 13:750, 14:"352", 15:"ARM64 FP ASIMD AES | 2400 | 8", 16:5563, 17:"Mali-G57 MC2", 18:"OpenGL ES 3.2", 19:"Google|9cc73f7a-91f6-40f6-87ec-5b67e597eb8c", 20:"59.152.5.188", 21:"en", 22:open_id, 23:"8", 24:"Handheld", 25:"Xiaomi 2312DRAABI", 26:region.upper(), 29:access_token, 30:1, 41:"Grameenphone", 42:"Cellular", 57:"7428b253defc164018c604a1ebbfebdf", 60:109685, 61:58294, 62:797, 63:18000, 64:58818, 65:109685, 66:58818, 67:109685, 73:2, 76:1, 78:3, 79:2, 81:"64", 83:"2019121229", 85:3, 86:"OpenGLES2", 87:4095, 88:8, 90:"Dhaka", 91:"C", 92:8043, 93:"android", 95:111207, 96:'{"cur_rate":[60,90,120],"support_etc2":false}', 97:1, 98:1, 99:"4", 100:"4", 103:1, 104:45174, 105:1}
    return AES.new(AES_KEY, AES.MODE_CBC, AES_IV).encrypt(pad(create_proto(P), 16))

def _major_login_sync(payload, sync_ts, login_host=LOGIN_HOST, release_version=FALLBACK_RELEASE_VERSION, max_retries=3):
    url = f"https://{login_host}/MajorLogin"
    headers = {"User-Agent": "UnityPlayer/2018.4.12f1", "Accept": "*/*", "X-GA-SV": str(sync_ts), "Authorization": "Bearer ", "X-GA": "v1 1", "ReleaseVersion": str(release_version), "Content-Type": "application/x-www-form-urlencoded"}
    for _ in range(max_retries):
        try:
            r = requests.post(url, headers=headers, data=payload, timeout=5.0, verify=False)
            if r.status_code in (200,201) and r.content and len(r.content) > 64: return r.content
        except Exception: pass
        time.sleep(0.5)
    return None

def ExtractMajorLogin(ml_resp):
    if not ml_resp or len(ml_resp) <= 64: return None
    cands = [ml_resp[64:], ml_resp] if ml_resp[0] != 0x0a else [ml_resp, ml_resp[64:]]
    for cand in cands:
        rf = _extract_raw_fields(cand)
        jb, kb, ib = rf.get(8), rf.get(22), rf.get(23)
        if isinstance(jb, bytes) and len(jb) > 50 and isinstance(kb, bytes) and isinstance(ib, bytes):
            ub = rf.get(10)
            return {"account_id": rf.get(1) if isinstance(rf.get(1), int) else None, "jwt": jb.decode("utf-8","ignore"), "url": ub.decode("utf-8","ignore") if isinstance(ub, bytes) else None}
    return None

async def major_register(rel_ver, access_token, oid, name, gv, login_url, lang="en"):
    f14 = bytes(ord(c) ^ KEYSTREAM[i % 32] for i, c in enumerate(oid))
    fields = {1:name, 2:access_token, 3:oid, 5:102000007, 6:4, 7:1, 13:1, 14:f14, 15:lang, 16:2, 20:"2.132.4", 21:1, 22:GGRE_RAW}
    proto = _enc_proto_std(fields)
    payload = AES.new(AES_KEY, AES.MODE_CBC, AES_IV).encrypt(pad(proto, 16))
    url = f"{login_url.rstrip('/')}/MajorRegister"
    hdrs = {"Accept":"*/*","Authorization":"Bearer","Content-Type":"application/x-www-form-urlencoded","ReleaseVersion":str(rel_ver),"User-Agent":"UnityPlayer/2018.4.12f1","X-GA":"v1 1","X-GA-SV":str(int(time.time()))}
    try:
        async with aiohttp.ClientSession() as s:
            async with s.post(url, headers=hdrs, data=payload, ssl=False, timeout=aiohttp.ClientTimeout(total=20)) as r:
                content = await r.read()
                if r.status != 200 or not content: return None
                for off in [0,64,48,32,80,16,8,96,128]:
                    if off >= len(content): continue
                    try:
                        p = dec_proto(content[off:])
                        if p and 3 in p: return {str(k): {"data": v} for k, v in p.items()}
                    except Exception: pass
                return None
    except Exception: return None

async def choose_region(region, jwt, login_url, sync_ts, rel_ver):
    if not jwt: return None
    proto = create_proto({1: region.upper()})
    payload = bytes.fromhex(encrypt_aes(proto.hex()))
    hdrs = {"Authorization":f"Bearer {jwt}","Content-Type":"application/x-www-form-urlencoded","ReleaseVersion":str(rel_ver),"User-Agent":"UnityPlayer/2018.4.12f1","X-GA":"v1 1","X-GA-SV":str(sync_ts)}
    try:
        async with aiohttp.ClientSession() as s:
            async with s.post(f"{login_url.rstrip('/')}/ChooseRegion", data=payload, headers=hdrs, ssl=False, timeout=aiohttp.ClientTimeout(total=10)) as r: return r.status
    except Exception: return None

async def get_login_data(payload, jwt, server_url, sync_ts, rel_ver):
    if not jwt: return None
    url = f"{server_url.rstrip('/')}/GetLoginData"
    hdrs = {"User-Agent":"UnityPlayer/2018.4.12f1","Accept":"*/*","X-GA-SV":str(sync_ts),"Authorization":f"Bearer {jwt}","X-GA":"v1 1","ReleaseVersion":str(rel_ver),"Content-Type":"application/x-www-form-urlencoded"}
    try:
        async with aiohttp.ClientSession() as s:
            async with s.post(url, headers=hdrs, data=payload, ssl=False, timeout=aiohttp.ClientTimeout(total=10)) as r:
                if r.status != 200: return None
                content = await r.read()
                for off in [0,64,48,32,80,16,128,8,96]:
                    if off >= len(content): continue
                    c = dec_proto(content[off:])
                    if c and len(c) >= 3: return {str(k): {"data": v} for k, v in c.items()}
        return None
    except Exception: return None

async def _create_one_async(region, name, device, lang, tid, ghost, vc):
    region_up = region.upper()
    try:
        rel_ver, remote_v, login_url, gop1, appv = vc
        if not login_url.endswith("/"): login_url += "/"
        lang = REGION_LANG.get(region_up, "en")
        gv = remote_v or appv
        aliases = REGION_ALIASES.get(region_up, [region_up])
        
        password = generate_M4MU_password()
        uid = await register_account(password, gop1, appv, tag=str(tid))
        if not uid: return None

        tok = await grant_token(uid, password, gop1, appv, tag=str(tid))
        if not tok: return None
        oid, at = tok["open_id"], tok["access_token"]

        mr = await major_register(FALLBACK_RELEASE_VERSION, at, oid, name, gv, FALLBACK_LOGIN_URL, lang)
        if not mr: return None

        await asyncio.sleep(1.5)
        sync_ts, sync_time = await asyncio.to_thread(get_server_time)
        ad, lp_used = None, None
        
        for _ in range(4):
            lp = PyL(at, oid, sync_time, region_up)
            ml_raw = await asyncio.to_thread(_major_login_sync, lp, sync_ts, LOGIN_HOST, FALLBACK_RELEASE_VERSION)
            parsed = ExtractMajorLogin(ml_raw)
            if parsed and parsed.get("jwt"):
                ad, lp_used = parsed, lp; break
            await asyncio.sleep(1.0)
        
        if not ad: return None
        acc_id = ad.get("account_id")
        jwt = ad["jwt"]; surl = ad.get("url")

        if not surl:
            chosen = None
            for reg_try in aliases:
                st = await choose_region(reg_try, jwt, FALLBACK_LOGIN_URL, sync_ts, FALLBACK_RELEASE_VERSION)
                if st == 200: chosen = reg_try; break
                await asyncio.sleep(0.8)
            if not chosen: return None
            await asyncio.sleep(1.5)
            ad2 = None
            for _ in range(4):
                lp3 = PyL(at, oid, sync_time, region_up)
                ml2 = await asyncio.to_thread(_major_login_sync, lp3, sync_ts, LOGIN_HOST, FALLBACK_RELEASE_VERSION)
                p2 = ExtractMajorLogin(ml2)
                if p2 and p2.get("url"):
                    ad2, lp_used = p2, lp3; break
                await asyncio.sleep(1.0)
            if not ad2: return None
            acc_id = ad2.get("account_id") or acc_id
            jwt = ad2["jwt"]; surl = ad2["url"]

        ld = await get_login_data(lp_used, jwt, surl, sync_ts, FALLBACK_RELEASE_VERSION)
        level = 1
        if ld:
            try: level = int(ld.get("6", {}).get("data", 1) or 1)
            except: pass
            acc_id = acc_id or ld.get("1", {}).get("data") or ld.get("5", {}).get("data")

        return {"uid": int(uid), "password": password, "account_id": str(acc_id) if acc_id else "N/A", "name": name, "region": "GHOST" if ghost else region_up, "jwt_token": jwt, "level": level, "date_created": datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
    except Exception:
        return None

# ═══════════════════════════════════════════════════════════════
#  FASTAPI APP
# ═══════════════════════════════════════════════════════════════
import aiohttp
import asyncio
from fastapi import FastAPI, Query
from fastapi.responses import PlainTextResponse

app = FastAPI(title="FOYSAL API", version="6.0")

@app.get("/")
@app.get("/api")
def root():
    return {"status": "online", "service": "FOYSAL API", "usage": "GET /generate?bio=YourBio&amount=1"}

# GET এবং POST দুইভাবেই কাজ করবে
@app.get("/generate", response_class=PlainTextResponse)
@app.post("/generate", response_class=PlainTextResponse)
def generate(
    bio: str = Query(default="FOYSAL VAI OP", description="Bio text"),
    amount: int = Query(default=1, description="Amount of accounts (max 10)"),
    region: str = Query(default="BD", description="Region")
):
    region_up = region.upper()
    start_ts = time.time()
    
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    vc = loop.run_until_complete(version_config(region_up))
    loop.close()

    accounts = []
    errors = []
    
    # Max limit 10 (Vercel timeout issue might stop it early)
    if amount > 10: amount = 10
    
    for i in range(amount):
        if time.time() - start_ts > 9.0:
            errors.append(f"Timeout limit reached. Generated only {len(accounts)}.")
            break
            
        device = random_device_info()
        candidate_name = _make_FOYSAL_name()
        
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        acc = loop.run_until_complete(_create_one_async(region_up, candidate_name, device, REGION_LANG.get(region_up, "en"), 1, False, vc))
        loop.close()

        if acc:
            acc['bio'] = bio
            try:
                enc = BoT.encrypt_bio(bio)
                st, body = BoT.send_api(enc, acc.get("jwt_token", ""))
                acc['bio_update_http_status'] = st
                acc['bio_update_response'] = str(body)[:150]
            except Exception as e:
                acc['bio_update_http_status'] = "error"
                acc['bio_update_response'] = str(e)
            accounts.append(acc)
        else:
            errors.append("Register failed")

    elapsed = round(time.time() - start_ts, 2)
    bio_ok = sum(1 for a in accounts if str(a.get("bio_update_http_status")) == "200")

    # ═══════════════════════════════════════════════════════════════
    #  TEXT BOX DESIGN (Like your terminal output)
    # ═══════════════════════════════════════════════════════════════
    out = "\n"
    out += "╔════════════════════════════════════════════════════════════════════════╗\n"
    out += "║ 🚀 FOYSAL REGISTER MODE STARTED                                        ║\n"
    out += "╠════════════════════════════════════════════════════════════════════════╣\n"
    out += f"║ 📋 Region: {region_up:<55} ║\n"
    out += f"║ 👤 Name  : {_FOYSAL_STYLIZED} + random ⁶-ᵈⁱᵍⁱᵗ = ¹² ᶜʰᵃʳˢ{' '*36} ║\n"
    out += f"║ 🎯 Target: {amount:<10} ⚡ Generated: {len(accounts):<28} ║\n"
    out += f"║ 📝 Bio   : {bio[:50]:<52} ║\n"
    out += "╚════════════════════════════════════════════════════════════════════════╝\n\n"

    for idx, a in enumerate(accounts, 1):
        out += "╔════════════════════════════════════════════════════════════════════════╗\n"
        out += f"║ ✨ FOYSAL ACCOUNT #{idx}/{amount} — LOGIN VERIFIED ✨{' '*(30-len(str(idx))-len(str(amount)))} ║\n"
        out += "╠════════════════════════════════════════════════════════════════════════╣\n"
        out += f"║ 📁 UID        : {a['uid']:<54} ║\n"
        out += f"║ 🔑 PASSWORD   : {a['password']:<54} ║\n"
        out += f"║ 👤 NAME       : {a['name']:<54} ║\n"
        out += f"║ 🎣 ACCOUNT ID : {a['account_id']:<54} ║\n"
        out += f"║ 🌍 REGION     : {a['region']:<54} ║\n"
        out += f"║ 📈 LEVEL      : {str(a['level']):<54} ║\n"
        out += f"║ ✅ IN-GAME    : LOGIN SUCCESSFUL{' '*38} ║\n"
        out += f"║ 📝 BIO STATUS : HTTP {a.get('bio_update_http_status', 'N/A')}{' '*47} ║\n"
        out += "╚════════════════════════════════════════════════════════════════════════╝\n\n"

    if errors:
        out += "⚠️ ERRORS:\n"
        for err in errors:
            out += f"- {err}\n"
            
    return out