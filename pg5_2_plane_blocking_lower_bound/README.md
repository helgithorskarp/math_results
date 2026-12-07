# At least 118 lines are needed to block the planes of PG(5,2)

Let $f(n,2)$ be the minimum number of projective lines in $\mathrm{PG}(n,2)$ such that every projective plane contains a selected line. We prove $f(5,2)\ge 118$. Together with the published construction this gives $118\le f(5,2)\le 122$. Orthogonal complementation gives the same interval for the binary covering number $C_2(6,4,3)$, where the arguments are vector dimensions. The lower bound in the 2025 paper is 114. [Kovács, Nagy and Szabó, Theorem 1.7 and Section 5](https://arxiv.org/html/2410.07937v2#S5).

## The 27-line hyperplanes

All dimensions in the proof are **vector dimensions**. Let $V=\mathbb F_2^6$ and write $\mathcal B_H$ for the selected lines contained in a hyperplane $H$ of $V$. Every $\mathcal B_H$ blocks the planes of $H$. By the minimum and equality case of Eisfeld and Metsch, $|\mathcal B_H|\ge 27$. At equality there is a point $p$ and a four-dimensional subspace $S\le H$ containing $p$. The cover consists of the seven lines in $S$ through $p$ and the twenty lines avoiding $p$ that project onto a line of a spread in $H/p$. The spread has five lines, each with four lifts. The model has 27 lines and blocks every plane. A plane avoiding $p$ projects injectively to a three-space in $H/p$ and hence contains a lifted spread line. A plane through $p$ projects to a two-space meeting $S/p$ in at least a point and hence contains a selected line through $p$. This is the unique equality model up to projectivity. [Eisfeld and Metsch](https://link.springer.com/article/10.1007/BF01200904), [Kovács, Nagy and Szabó, Theorem 1.3 and Remark 3.30](https://arxiv.org/html/2410.07937v2).

Call $p$ the center of $H$. It is unique because each other point is on two lifts above its unique spread line and at most one selected line through $p$. Every three-space in the four-dimensional quotient contains exactly one spread line. Indeed it meets each spread line, and the five intersections partition its seven points. Let $A_H$ be the inverse image of the unique spread line contained in $S/p$. It is a three-space through $p$.

Suppose all point degrees in $\mathcal B$ are at most ten. Any two 27-line hyperplanes with center $p$ use the same $S$, since two different four-spaces through $p$ share at most three lines through $p$, giving a union of at least eleven selected lines through $p$. Write $S_p$ for the common four-space. The three ambient hyperplanes containing $S_p$ are the only possible 27-line hyperplanes with center $p$. If two of them have center $p$, their intersection is $S_p$. The selected lines in that intersection which avoid $p$ are the four lines of $A_H$ avoiding $p$. These span $A_H$, so it is the same for both hyperplanes. Write $A_p$ for this associated three-space, including when only one 27-line hyperplane has center $p$.

### Intersections of 27-line hyperplanes

Let $H,G$ be distinct 27-line hyperplanes, and put $T=H\cap G$. Compute the selected lines in $T$ from the model in $H$, whose center is $p$.

- If $p\notin T$, the trace consists of five lines, one lift in the complement $T$ for each spread line.
- If $T=S_p$, the trace consists of eleven lines, seven through $p$ and four avoiding $p$ in $A_p$.
- Otherwise, if $p\in T$, the trace consists of seven lines. Let $D$ be the inverse image in $T$ of the unique spread line in $T/p$ and let $F=T\cap S_p$. The trace consists of the four lines of $D$ avoiding $p$ and the three lines of $F$ through $p$.

In the seven-line case, if $D=F$ then the trace is the full line set of the three-space $A_p=D=F$. If $D\ne F$, the trace determines $p$. The points of degree at least two in the trace are precisely the points in $D$. In that plane the two missing lines both pass through $p$, and their intersection specifies $p$.

Now assume $H$ and $G$ have different centers $p,q$. If the trace has eleven lines, it forces $S_p=S_q=T$. Since $H$ contains all seven selected lines of $S_q$ through $q$, this contradicts uniqueness of the center of $H$. By the trace sizes, either both centers lie in $T$ or neither does. If they both lie in $T$, the seven-line trace must be a full plane. Indeed the full plane trace spans a three-space and the other seven-line trace spans the four-space $T$ and determines its center uniquely. Thus $A_p=A_q=T\cap S_p=T\cap S_q$. Conversely, if $A_p=A_q$ then $H$ and $G$ both contain this three-space and hence both centers. In particular, a 27-line hyperplane contains the centers associated with its own three-space and avoids every center associated with a different one.

### At most fifteen 27-line hyperplanes

Let $s$ be the number of distinct associated three-spaces, and call the hyperplanes with the same associated three-space a group. If $s=0$ the bound is immediate. If $s=1$, all the hyperplanes contain a fixed three-space, so there are at most seven. For $s\ge2$, choose one center $p_i$ and corresponding hyperplane normal $h_i$ from each group. Then $h_i(p_j)$ is $0$ for $i=j$ and $1$ otherwise. Over $\mathbb F_2$ this matrix is $I+J$. Its kernel is zero for even $s$ and is spanned by the all-ones vector for odd $s$. Its rank is at most $6$, hence $s\le7$.

For $s\ge2$, all normals in one group lie in the three-dimensional annihilator of its associated three-space and evaluate to $1$ on any center from a different group. Thus each group has at most four hyperplanes. This suffices when $s\le3$. Let $K=\langle p_1,\ldots,p_s\rangle$ and $r=\dim K$. Normals in the same group agree on all of $K$, so a group has at most $2^{6-r}$ normals. When $s$ is $6$ or $7$, the matrix rank gives $r=6$ and there are at most seven hyperplanes in total. For $s$ equal to $4$ or $5$, the matrix has rank $4$. If $r\ge5$, each group has at most two hyperplanes.

It remains to consider $s\in\{4,5\}$ and $r=4$. If a group had four normals, they would fill a coset of $K^\perp$. Since they all vanish on that group's three-space $A$, their pairwise differences give $K^\perp\subseteq A^\perp$ and therefore $A\subseteq K$. The evaluations by $h_1,\ldots,h_s$ distinguish the vectors of $K$ because the matrix on the spanning vectors $p_i$ has rank $4$. Every center in $A$ assigned to this group has the same evaluations as the group's representative, so that group has just one center. A center accounts for at most three hyperplanes. This contradiction bounds each group by three and the total by fifteen.

## The excess calculation

Write $m=|\mathcal B|$ and, for each hyperplane $H$, put $e_H=|\mathcal B_H|-27\ge 0$. Every line lies in fifteen hyperplanes, and there are 63 hyperplanes, so

$$E:=\sum_H e_H=15m-1701.$$

For a nonzero point $x$, a selected line through $x$ lies in fifteen hyperplanes containing $x$, and a line avoiding $x$ lies in seven of them. There are 31 hyperplanes containing $x$. If $d(x)$ is its selected-line degree, subtraction gives

$$\sum_{H\not\ni x} e_H=(15m-1701)-(7m+8d(x)-31\cdot27)=8(m-108-d(x)).$$

Consequently $d(x)\le m-108$, and the excess outside any point is a multiple of eight. These identities also give divisibility at $x=0$, for which the outside sum is empty. The first incidence count yields $m\ge114$. For $114\le m\le116$, we have $E\le39$, so at least $63-39=24$ hyperplanes have 27 selected lines. The degree bound gives $d(x)\le8$, so the fifteen-hyperplane bound rules this out.

At $m=117$, $E=54$ and $d(x)\le9$. Define the signed coefficients $a_H=1-e_H$, with total $9$. If $z$ denotes the number of 27-line hyperplanes, the total positive mass is $z\le15$ and the negative mass is $z-9\le6$. Hence $\sum_H a_H^2\le15+6^2=51$. For each $x\in V$, put $w_x=\sum_{H\not\ni x}a_H$. Both the unweighted count of hyperplanes avoiding $x$ (32 for $x\ne0$) and the excess sum are multiples of eight. Since $-6\le w_x\le15$, we have $w_x\in\{0,8\}$.

Each hyperplane avoids 32 vectors, and each pair of distinct hyperplanes simultaneously avoids 16 vectors because their normals are linearly independent. Thus

$$\sum_x w_x=32\cdot9=288,\qquad \sum_x w_x^2=16\left(9^2+\sum_H a_H^2\right)\le2112.$$

But $w_x^2=8w_x$ gives $\sum_x w_x^2=2304$, a contradiction. This proves $f(5,2)\ge118$.

The published hyperplane recurrence gives $f(n,2)\ge\lceil (2^{n+1}-1)f(n-1,2)/(2^{n-1}-1)\rceil$. Starting with 118 gives the lower bounds 484, 1960, 7887 and 31641, respectively, for projective dimensions 6 through 9. [Kovács, Nagy and Szabó, Theorem 1.7](https://arxiv.org/html/2410.07937v2#S1.Thmtheorem7).

## Reproducing the trace check

Run `python3 verify_traces.py` from this directory. The checker uses the standard library and was run with Python 3.14.7. It fixes one four-space $T$ of $\mathbb F_2^5$, exhausts every possible center, quotient spread and pencil solid, and compares the resulting labelled traces in $T$. It also directly checks that one representative 27-line model blocks every plane. The mathematical proof uses the published classification of the 27-line covers. The checker validates the intersection calculation from the equality model and does not search for a 118-line cover.

```text
Quotient spreads: 56
Models checked: 26040
spread: 13440
full plane: 1680
recoverable center: 10080
pencil solid: 840
Distinct labelled seven-line traces: 645
Lower bounds in projective dimensions 6–9: [484, 1960, 7887, 31641]
```

The dated literature check located the 114–122 interval in Kovács, Nagy and Szabó and no subsequent bound of 118 or higher for these parameters. The search covered the descriptions by projective containment and binary covering duality. Priority remains provisional.
