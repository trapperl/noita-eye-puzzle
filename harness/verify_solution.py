# Independent re-implementation of the claimed Noita eye cipher (Amon0x/noita-eyes), run on our own transcription.
import csv, sys
M=2147483647; A=16807; N=83
def initial_deck(seed=234899046):
    d=list(range(N)); s=seed
    for i in range(N-1,0,-1):
        s=A*s%M; j=(i*s+M//2)//M          # nearest-integer rounding of i*s/M
        d[i],d[j]=d[j],d[i]
    return d
alpha={}
for i,ch in enumerate("zyxwvutsrqponmlkjihgfedcba"): alpha[i]=ch
alpha[26]='.'; alpha[27]=','; alpha[28]=' '; alpha[33]='?'
for i,ch in enumerate("ABCDEFGHIJKLMNOPQRSTUVWXYZ"): alpha[47+i]=ch
for i in range(10): alpha[73+i]=str(i)
def decrypt(cards):
    d=initial_deck(); out=[]
    for c in cards:
        p=d.index(c); out.append(alpha.get(p,f"<{p}>"))
        d.insert(p,d.pop())                 # last card into the selected slot
        d[::2],d[1::2]=d[41:],d[:41]        # perfect interleave, longer half first
    return "".join(out)
rows=list(csv.reader(open(sys.argv[1])))
msgs={r[1]:[int(x) for x in r[2:] if x!=''] for r in rows[1:]}
order=['East 1','West 1','East 2','West 2','East 3','West 3','East 4','West 4','East 5']
claimed=[l.rstrip('\n') for l in open(sys.argv[2]) if l.strip()]
ok=0
for name,cl in zip(order,claimed):
    txt=decrypt(msgs[name]); match=(txt==cl)
    ok+=match; print(f"{name}: {'MATCH' if match else 'DIFF '} {txt!r}")
    if not match: print("   claimed:",repr(cl))
print(f"\n{ok}/9 messages match the claimed plaintext exactly (trailing spaces included)")
