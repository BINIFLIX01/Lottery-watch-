import requests, hashlib, warnings, time, re
from datetime import datetime, timedelta
warnings.filterwarnings("ignore")

URL = "https://www.bhutanluckylottery.com/results.htm"

def ist():
    return (datetime.now() + timedelta(hours=5, minutes=30)).strftime("%d/%m/%Y %I:%M:%S %p")

def ist_date():
    return (datetime.now() + timedelta(hours=5, minutes=30)).strftime("%d %b %Y")

def get_hash_and_text():
    r = requests.get(URL, headers={"User-Agent":"Mozilla/5.0"}, timeout=20, verify=False)
    return hashlib.md5(r.text.encode()).hexdigest(), r.text

try:
    old = open("last_hash.txt").read().strip()
except:
    old = ""

print("Started at IST:", ist(), "Old Hash:", old)

# Check every 30 sec for 4.5 mins = 9 checks per GitHub run
for i in range(9):
    try:
        new_hash, text = get_hash_and_text()
        now = ist()
        today = ist_date()

        if new_hash != old:
            print(f"CHANGED AT {now} !!!")
            # Try to extract numbers - clean text snippet
            clean = re.sub(r'<[^>]+>', ' ', text)
            clean = re.sub(r'\s+', ' ', clean)[:2000]

            with open("last_hash.txt","w") as f: f.write(new_hash)
            with open("admin_edit_proof.txt","a", encoding="utf-8") as f:
                f.write(f"\n{'='*60}\n")
                f.write(f"DATE: {today}\n")
                f.write(f"EXACT TIME ADDED (IST): {now}\n")
                f.write(f"URL: {URL}\n")
                f.write(f"New Hash: {new_hash}\n")
                f.write(f"PAGE DATA:\n{clean}\n")
                f.write(f"{'='*60}\n")
            print("Proof saved for", today)
            break
        else:
            print(f"[{now}] No change... check {i+1}/9")
    except Exception as e:
        print("Error:", e)
    if i < 8:
        time.sleep(30)
