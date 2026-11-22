# Three derivative layers can be necessary at every order from 32 onward

For every integer \(n\ge32\), two nonisomorphic proper trees of order \(n\)
have equal layers 0, 1, and 2 of the specialized first chromatic-symmetric
derivative, but differ in layer 3. The full derivative determines each among
proper trees. Here layer \(j\) means that \(j\) skeleton edges were selected;
for these eight-vertex skeletons it is the part with \(8-j\) power-sum factors.

## The two trees

Use skeleton vertices \(A_0,A_1,B_0,B_1,C,D,F,H\) with weights
\(2,2,3,3,4,5,6,h\), where \(h=n-25\ge7\). Attach \(w-1\) new leaves at
each vertex of weight \(w\). Start with the edges
\(A_0C,A_1C,A_0D,B_0F,B_1H\), and add either
\(\{A_0B_0,A_1B_1\}\) (tree I) or
\(\{A_0B_1,A_1B_0\}\) (tree II). The weighted skeletons are connected,
and each has seven edges, so both are trees. The uniquely weighted neighbors
\(D\) and \(F\) distinguish \(A_0\) and \(B_0\), which are adjacent only in I.

The forest profiles through layer 2 agree even before specializing the
weights. A forest using no switched edges is common; the two switched edges
together give two disjoint \(AB\) components. With one switched and one
common edge, a common edge meets at most one of the switched endpoints. The
two choices for the switched edge therefore give the same two profiles on
both sides. The derivative contributions depend only on these profiles.

## Three coefficients reconstruct both trees from the common header

By [Awan, Lemma 2.4](https://arxiv.org/html/2609.13464v2#S2), the full
derivative determines the order, skeleton size, weight multiplicities and
edge-type counts. This recovery uses the one-factor term as well as the
top layers. It forces the edge-type multiset \(AC,AC,AD,BF,BH,AB,AB\).
Relabel within each repeated class so that \(D\) and \(F\) attach to
\(A_0\) and \(B_0\), respectively. The two \(AC\) edges are forced.
There are two ways to attach \(H\), and the \(AB\) edges must collectively
touch both B vertices: otherwise one of the B vertices and its attached
unique leaves would be disconnected from the A vertices. Each of these
choices yields a tree, so there are exactly eight candidates.

In the following table, coefficients omit the common layer sign
\((-1)^{n-8-1+j}\). Write \(p_{(i_1,\ldots,i_r)}=\prod_k p_{i_k}\).
The columns use, respectively, layer 2 at indices \((2,2,3,3,5,h+9)\),
layer 2 at \((3,4,4,6,7,h)\), and layer 3 at \((4,4,7,9,h)\).

| Neighbor of H | AB edges | First | Second | Third |
|---|---|---:|---:|---:|
| B0 | A0B0, A0B1 | 3 | 0 | 0 |
| B0 | A0B0, A1B1 | 3 | 3 | 3 |
| B0 | A0B1, A1B0 | 3 | 3 | 0 |
| B0 | A1B0, A1B1 | 3 | 6 | 3 |
| B1 | A0B0, A0B1 | 0 | 0 | 0 |
| B1 | A0B0, A1B1 (I) | 0 | 3 | 3 |
| B1 | A0B1, A1B0 (II) | 0 | 3 | 0 |
| B1 | A1B0, A1B1 | 0 | 6 | 3 |

These values hold for every \(h\ge7\). The first two coefficients leave
precisely I and II for either tree's derivative, and the third distinguishes
them: the signed coefficients are \(3(-1)^{h+1}\) and zero.
This proves reconstruction from the full derivative with just these three
additional coefficients after recovering the header.

## Checking the table for the whole infinite family

By [Awan, Proposition 2.1](https://arxiv.org/html/2609.13464v2#S2), enumerate
the \(j\)-edge subsets of each skeleton. For each connected component \(U\),
let \(s(U)\) be its weight and mark \(U\) once: lower its index by one and
add the coefficient \(s(U)-|U|\), omitting marks that introduce \(p_1\).
This gives the table over affine index multisets, with the single
variable-size component contributing an index of the form \(h+d\).
There is exactly one such index per term. For two different affine
multisets to coincide at a value of \(h\), their variable indices must
have different offsets; otherwise cancel the identical index from both
multisets. With different offsets, the variable index of one multiset
must equal a constant index \(c\) in the other, so any collision is at
\(h=c-d\). The accompanying certificate checks precisely this finite set
of possible exceptions against the affine table. It verifies a symbolic
family and all of its specializations, rather than scanning up to a bound.

The 32-vertex starting order is minimal for *this multiplicity pattern with
six distinct weights*: the smallest possible sum is
\(2+3+4+5+6+7+2+3=32\). This is not a minimum over all proper-tree families.
