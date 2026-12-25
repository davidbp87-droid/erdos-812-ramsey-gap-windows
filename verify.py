#!/usr/bin/env python3
"""Verifier for Erdős #812 explicit finite window bounds.
Table arithmetic from cited Ramsey lower bounds (DS1 rev.18);
explicit finite certificates: r(3,3)=6 by exhaustive enumeration of
2^15 colourings, Paley-17 no monochromatic K4, blue-join of explicit
(3,4)-good (circulant C8(1,4)) and (3,3)-good (C5) colourings giving
r(3,6)>=14; negative controls. Cited bounds are inputs, not re-proved."""
import itertools, sys
from fractions import Fraction
fails=[]
def check(name,cond):
    print(("PASS " if cond else "FAIL ")+name)
    if not cond: fails.append(name)
r3={3:6,4:9,5:14,6:18,7:23,8:28,9:36,10:40,11:47,12:53,13:61,14:67,15:74}
r4={4:18,5:25,6:36,7:49,8:59,9:73,10:92,11:102,12:128,13:139,14:148,15:159}
r3_claim={19:109,20:112}
diag={4:(18,18),5:(43,46),6:(102,160)}
w2={n:r3[n+2]-1 for n in range(1,14)}
w2_claim={n:r3_claim[n+2]-1 for n in (17,18)}
w3={n:r4[n+3]-1 for n in range(1,13)}
print("w2",w2); print("w2_claim(unrefereed input)",w2_claim); print("w3",w3)
check("w2 values",[w2[n] for n in range(1,14)]==[5,8,13,17,22,27,35,39,46,52,60,66,73])
check("w3 values",[w3[n] for n in range(1,13)]==[17,24,35,48,58,72,91,101,127,138,147,158])
check("w2 claim values",[w2_claim[17],w2_claim[18]]==[108,111])
check("w2 does not beat 2-gap BEFS sum in range n=2..13 (honest comparison)",all(w2[n]<(4*n-4)+(4*(n+1)-4) for n in range(2,14)))
check("w3 beats 3-gap BEFS sum for n=7..12",all(w3[n]>sum(4*(n+i)-4 for i in range(3)) for n in range(7,13)))
q4=(Fraction(diag[5][0],diag[4][1]),Fraction(diag[5][1],diag[4][0]))
q5=(Fraction(diag[6][0],diag[5][1]),Fraction(diag[6][1],diag[5][0]))
d5=(diag[6][0]-diag[5][1],diag[6][1]-diag[5][0])
print("q4 in",q4,"q5 in",q5,"Delta5 in",d5)
check("q4 enclosure",q4==(Fraction(43,18),Fraction(23,9)))
check("q5 enclosure",q5==(Fraction(51,23),Fraction(160,43)))
check("Delta5 enclosure",d5==(56,117))
# r(3,3)=6 exhaustive: all 2^15 colourings of K6 have mono triangle; C5 colouring of K5 has none
edges=[(i,j) for i in range(6) for j in range(i+1,6)]
eidx={e:i for i,e in enumerate(edges)}
def mono_tri(mask,N=6):
    for a,b,c in itertools.combinations(range(N),3):
        cols={(mask>>eidx[(x,y)])&1 for x,y in [(a,b),(a,c),(b,c)]}
        if len(cols)==1: return True
    return False
check("every 2-colouring of K6 has monochromatic triangle",all(mono_tri(m) for m in range(1<<15)))
c5mask=0
for i in range(5):
    a,b=sorted((i,(i+1)%5)); c5mask|=1<<eidx[(a,b)]
check("C5 red colouring of K5 has no monochromatic triangle",not mono_tri(c5mask,5))
# Paley-17
res={1,2,4,8,9,13,15,16}
red=lambda i,j:(i-j)%17 in res
mono=sum(1 for S in itertools.combinations(range(17),4) if len({red(a,b) for a,b in itertools.combinations(S,2)})==1)
check("Paley-17 no monochromatic K4 (R(4)>=18)",mono==0)
# Blue join: red = circulant C8(1,4) on 0..7, C5 on 8..12, cross blue
def col(i,j):
    if i>j: i,j=j,i
    if j<8: return 1 if (j-i) in (1,4,7) else 0
    if i>=8: return 1 if (j-i) in (1,4) else 0
    return 0
bad=any(all(col(x,y)==1 for x,y in itertools.combinations(S,2)) for S in itertools.combinations(range(13),3)) or \
    any(all(col(x,y)==0 for x,y in itertools.combinations(S,2)) for S in itertools.combinations(range(13),6))
check("blue join: (3,6)-good on 13 vertices, r(3,6)>=14",not bad)
check("negative: tampered r(3,15)=75 would change w2[13]",(75-1)!=w2[13])
check("negative: wrong index r(3,n+1)-1 differs",r3[14]-1!=w2[13])
check("negative: wrong Paley residue set asymmetric",any(((i-j)%17 in {1,2,3,4})!=((j-i)%17 in {1,2,3,4}) for i in range(17) for j in range(17)))
print("ALL PASS" if not fails else f"{len(fails)} FAILURES {fails}")
sys.exit(1 if fails else 0)
