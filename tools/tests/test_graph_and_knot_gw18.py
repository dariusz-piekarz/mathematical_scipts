"""Exact checks for Gauss parity, rotation systems and 3-crossing classification."""
from itertools import product


def matchings(items):
    if not items:
        yield []
        return
    a=items[0]
    for b in items[1:]:
        rest=[x for x in items if x not in (a,b)]
        for pairs in matchings(rest):
            yield [(a,b)]+pairs


def face_lengths(pairs, signs):
    n=len(pairs)
    rot={}
    for (i,j),s in zip(pairs,signs):
        cycle=[(i,1),(j,s),(i,-1),(j,-s)]
        rot.update(dict(zip(cycle,cycle[1:]+cycle[:1])))
    invol={}
    for i in range(1,2*n+1):
        a,b=(i,1),((i%(2*n))+1,-1)
        invol[a]=b;invol[b]=a
    perm={x:rot[invol[x]] for x in rot}
    assert set(perm)==set(perm.values())
    seen=set(); lengths=[]
    for x in perm:
        if x in seen:continue
        y=x; length=0
        while y not in seen:
            seen.add(y);y=perm[y];length+=1
        lengths.append(length)
    assert sum(lengths)==4*n
    return lengths


def test_small_shadows():
    checked=0
    for n in range(1,6):
        for pairs in matchings(list(range(1,2*n+1))):
            parity=all((j-i)%2==1 for i,j in pairs)
            adjacent=any(j-i in (1,2*n-1) for i,j in pairs)
            if parity and n<=2:assert adjacent
            if parity and n==3 and not adjacent:
                assert pairs==[(1,4),(2,5),(3,6)]
            # For n<=4 check every possible rotation; n=5 parity
            # obstruction is checked with a fixed rotation and its mirror.
            orientations=product((1,-1),repeat=n) if n<=4 else [(1,)*n,(-1,)*n]
            for signs in orientations:
                f=len(face_lengths(pairs,signs))
                if f==n+2:
                    assert parity
                assert (2+n-f)%2==0 and 2+n-f>=0
                checked+=1
    return checked


def test_three_crossing_classification():
    p=[(1,4),(2,5),(3,6)]
    expected={(1,1,1):[6,4,2],(1,1,-1):[4,6,2],(1,-1,1):[3,2,3,2,2],
              (1,-1,-1):[6,2,4],(-1,1,1):[2,6,4],(-1,1,-1):[2,3,2,3,2],
              (-1,-1,1):[6,4,2],(-1,-1,-1):[4,6,2]}
    for signs,lens in expected.items():
        assert sorted(face_lengths(p,signs))==sorted(lens)
        assert (len(lens)==5)==(signs in [(1,-1,1),(-1,1,-1)])
    for signs in product((1,-1),repeat=3):
        total=sum(signs)
        assert (abs(total)==3)==(len(set(signs))==1)
        if abs(total)==1:
            stack=[]
            for e in signs:
                if stack and stack[-1]==-e:stack.pop()
                else:stack.append(e)
            assert stack==[total]
    return len(expected)*2


if __name__=='__main__':
    print(f'GW18: {test_small_shadows()} parity/rotation cases, {test_three_crossing_classification()} three-crossing models')
