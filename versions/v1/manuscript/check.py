"""Exact finite calculations for the six-qubit example. Run with Python 3.9+."""
from fractions import Fraction as F
from itertools import product
from math import prod

pairs = ["123456", "123645", "142356", "162345", "162534"]
x = [3, -4, -3, -8, -5]
Q = [[15,-9,-6,-19,-12], [-9,16,8,27,16], [-6,8,9,19,14],
     [-19,27,19,54,35], [-12,16,14,35,25]]
def dot(v,w):
    return sum(a*b for a,b in zip(v,w))
def mv(A,v):
    return [dot(row,v) for row in A]
def require(ok):
    if not ok:
        raise ValueError("Arithmetic mismatch")

M = [list(map(F,row)) for row in Q]
require(list(map(list,zip(*M))) == M)
piv = []
while M:
    p = M[0][0]
    require(p>0)
    piv.append(p)
    M = [[a - row[0]*b/p for a,b in zip(row[1:],M[0][1:])] for row in M[1:]]
require(piv == [15,F(53,5),F(253,53),F(1438,759),F(1407,1438)])
print("Positive pivots", *piv)

V = []
for bits in product(range(2),repeat=6):
    row = [prod(bits[int(j)-1]-bits[int(i)-1] for i,j in zip(s[::2],s[1::2])) for s in pairs]
    V.append(row)
    y = dot(row,x)
    require(y*y == dot(row,mv(Q,row)))
    if sum(bits)==3 and bits[0]==0:
        print(''.join(map(str,bits)), *row, "square", y*y)
u = mv(V,x)
z = mv(zip(*V),u)
require(dot(u,u)==596)
f = F(dot(z,mv(Q,z)),596**2)
require(f==F(19798,22201)<F(9,10))
print("64 matching diagonal entries. Common numerator trace",dot(u,u))
print("Fidelity",f)

# Solve Q u = x and check the boundary of the line through xx^T and Q.
y = [F(i,1407) for i in [55,-35,-450,-279,410]]
require(mv(Q,y)==x)
a = dot(x,y)
require(a==F(1837,1407))
t = a/(a-1)
B = [[t*q+(1-t)*xi*xj for q,xj in zip(row,x)] for row,xi in zip(Q,x)]
require(mv(B,y)==[0]*5)
for row,k in zip(V,u):
    require(dot(row,mv(B,row))==k*k)
f2 = dot(z,mv(B,z))/596**2
require(f2==1+t*(f-1)==F(5132119,9546430))
M = B
for i in range(4):
    p = M[0][0]
    require(p>0)
    M = [[a-row[0]*b/p for a,b in zip(row[1:],M[0][1:])] for row in M[1:]]
require(M==[[0]])
print("Boundary parameter",t,"real rank 4, fidelity", f2)

