# Offline replay of selected calculations on saved numerical evidence.
import json, hashlib, math
from decimal import Decimal
from pathlib import Path

def check(ok, label):
    if not ok:
        raise ValueError(label)

raw = Path(__file__).with_name('values.json').read_bytes()
check(hashlib.sha256(raw).hexdigest() == 'd3853522fcf4df9b0b62040ba27a7bb7388ecd6559fe5ddf3b54027092beaf3a', 'input fingerprint')
data = json.loads(raw)
def s8(r):
    return float(r['sigma8'])*math.sqrt(float(r['omega_m'])/0.3)
ref=next(s8(r) for r in data['rows'] if r['delta_s8']=='--')
miss=[]
for r in data['rows']:
    if r['delta_s8']=='--':
        continue
    shift=s8(r)-ref
    printed=float(r['delta_s8'])
    check(shift*printed>0 or shift==printed,'direction')
    if abs(shift-printed)>0.005:
        miss.append(r['setup'])
    print(r['setup'],shift,printed)
check(len(data['rows'])==25 and set(miss)==set(data['outside']),'plug-in differences')
ratio=Decimal(data['journal_text'])/Decimal(data['journal_table'])
print('Journal uncertainty ratio',ratio)
check(ratio==10,'factor')
print('PASS: selected summary calculations')
