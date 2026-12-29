import sys; from quilts import Q; from flatten import check
out=sys.argv[1]
for n in ([int(a) if a.isdigit() else a for a in sys.argv[2:]] or Q): check(Q[n],f'{out}/f{n}.jpg'); print(n)
