"""DC resistive networks using nodal analysis and ideal fixed voltages."""
import math
from .core import _real


def _solve(a, b):
    """Gaussian elimination with partial pivoting."""
    n = len(b)
    for k in range(n):
        p = max(range(k, n), key=lambda i: abs(a[i][k]))
        if a[p][k] == 0:
            raise ValueError('Singular network: check ground and connections')
        a[k], a[p] = a[p], a[k]
        b[k], b[p] = b[p], b[k]
        for i in range(k+1, n):
            q = a[i][k]/a[k][k]
            for j in range(k+1, n):
                a[i][j] -= q*a[k][j]
            a[i][k] = 0.0
            b[i] -= q*b[k]
    x = [0.0]*n
    for i in range(n-1, -1, -1):
        x[i] = (b[i]-math.fsum(a[i][j]*x[j] for j in range(i+1,n)))/a[i][i]
    return x


def solve_dc(resistors, fixed_voltages=None, current_sources=()):
    """Return node voltages. Resistors: (a,b,ohms); sources: (a,b,A), a -> b.

    Node names are strings; '0' is ground. Fixed voltages are relative to ground.
    Every unknown node must have a resistive path to a fixed node. No floating
    ideal voltage sources or dependent sources are supported.
    """
    fixed = {'0': 0.0}
    for node, voltage in (fixed_voltages or {}).items():
        if not isinstance(node, str) or not node:
            raise ValueError('Node names must be nonempty strings')
        voltage = _real(voltage, 'voltage')
        if node == '0' and voltage != 0:
            raise ValueError('Ground voltage must be zero')
        fixed[node] = voltage
    r = [(a,b,_real(v,'resistance',positive=True)) for a,b,v in resistors]
    s = [(a,b,_real(v,'current')) for a,b,v in current_sources]
    nodes = set(fixed)
    adjacency = {}
    for a,b,_ in r+s:
        if any(not isinstance(x,str) or not x for x in (a,b)):
            raise ValueError('Node names must be nonempty strings')
        nodes.update((a,b))
    for a,b,_ in r:
        adjacency.setdefault(a,set()).add(b)
        adjacency.setdefault(b,set()).add(a)
    reachable = set(fixed)
    queue = list(fixed)
    while queue:
        for neighbor in adjacency.get(queue.pop(), ()):
            if neighbor not in reachable:
                reachable.add(neighbor); queue.append(neighbor)
    if nodes-reachable:
        raise ValueError('Floating nodes: '+', '.join(sorted(nodes-reachable)))
    unknown = sorted(nodes-set(fixed)); ix = {v:i for i,v in enumerate(unknown)}
    n = len(unknown); matrix = [[0.0]*n for _ in range(n)]; rhs = [0.0]*n
    for a,b,res in r:
        if a == b: continue
        g = 1/res
        for u,v in ((a,b),(b,a)):
            if u not in ix: continue
            i = ix[u]; matrix[i][i] += g
            if v in ix: matrix[i][ix[v]] -= g
            else: rhs[i] += g*fixed[v]
    for a,b,current in s:
        if a in ix: rhs[ix[a]] -= current
        if b in ix: rhs[ix[b]] += current
    return {**fixed, **dict(zip(unknown,_solve(matrix,rhs)))}


def thevenin(resistors, positive, negative='0', *, fixed_voltages=None, current_sources=()):
    """Open-circuit Vth, Rth and signed Norton current (positive -> negative load).

    Remove the load before calling. Returns None for Norton current if Rth=0.
    Independent voltage sources are ground-referenced; current sources open
    when calculating Rth. Both terminals must be connected to the network.
    """
    resistors = list(resistors); sources = list(current_sources)
    if positive == negative: raise ValueError('Distinct terminals required')
    v = solve_dc(resistors,fixed_voltages,sources)
    if positive not in v or negative not in v: raise ValueError('Unknown terminal')
    vth = v[positive]-v[negative]
    zero = {node:0.0 for node in (fixed_voltages or {})}
    test = solve_dc(resistors,zero,[(negative,positive,1.0)])
    rth = test[positive]-test[negative]
    if rth < 0: raise ValueError('Invalid equivalent resistance')
    return {'voltage_v':vth,'resistance_ohm':rth,'norton_current_a':vth/rth if rth else None}
