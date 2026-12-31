"""Test the projected collision with a purification and coherent reuse of a reflection."""
import numpy as np
from math import pi,sin,cos
d,r,k=3,2,2
I=np.eye(d**(k+1))
H=sum(I[np.arange(len(I)).reshape(d,d,d).swapaxes(i,2).ravel()] for i in range(k))
eig,U=np.linalg.eigh(H)
v=np.diag([1,1,0])/np.sqrt(r)
# Columns append the entire inaccessible purification to each data basis vector.
W=np.kron(np.eye(d*d),v.reshape(-1,1))
def compress(A):
    return W.T@np.kron(A,np.eye(d))@W
G=compress(H)
variance=np.linalg.norm(compress(H@H)-G@G,2)
assert abs(variance-2.25)<1e-12
for h in [.07,.13,.21]:
    B=compress((U*np.exp(-1j*h*eig))@U.T)
    ideal=np.diag(np.exp(-1j*h*G.diagonal()))
    deficit=np.linalg.norm(B-ideal,2)
    assert deficit<=h*h*variance/2+1e-12
    print(h,'amplitude deficit',round(deficit,9),'bound',round(h*h*variance/2,9))
m=5
theta=pi/(4*k*m)
v=np.array([cos(theta),sin(theta)])
R=np.diag([-1,1])@(np.eye(2)-2*np.outer(v,v))
state=np.array([1.,0.,0.,-1.])/np.sqrt(2)
assert abs(state@np.linalg.matrix_power(np.kron(R,R),m)@state)<1e-12
