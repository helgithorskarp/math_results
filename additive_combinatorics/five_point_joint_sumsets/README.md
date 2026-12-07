# Joint sumset sizes for five integers

For a finite integer set $A$, write $jA$ for the sums of exactly $j$ elements of $A$, with repetition allowed. There are 129 possible triples $(|2A|,|3A|,|4A|)$ for $|A|=5$. Each row of the table includes the lexicographically first minimum-diameter witness with minimum zero. The greatest of the minimum diameters is **41**, attained only by the triple $(15,35,70)$. The least integer $D$ such that every triple occurs for some $A\subseteq[0,D]$ is therefore 41. [Complete spectrum and witnesses](spectrum.csv).

There are 32 attainable pairs $(|2A|,|3A|)$. For each pair the possible fourth sizes fill an interval, except at $(13,23)$, where the possible sizes are **31 and 33**. For example, $\{0,1,3,6,8\}$ gives 31 and $\{0,1,5,7,9\}$ gives 33. To define equivalence, translate each set to minimum zero, divide by the gcd of the marks, and allow reflection in the resulting interval. The exceptional fibre has exactly 16 classes. One class gives 31 and fifteen give 33. [Primitive representatives](fibre_13_23.csv).

This is a finite case of Nathanson’s Problem 2 and Rajagopal’s joint question in `5.5. Nathanson also posed the minimum interval problem for the individual cardinality $|hA|$, and Zhang determined that minimum for four-point sets. The finite reduction below specializes Shin’s Theorem 7.2 and uses the single-relation count of O’Bryant’s Theorem 2. [Nathanson’s Problem 2](https://arxiv.org/html/2411.02365v1), [Rajagopal `5.5](https://arxiv.org/html/2510.23022v2), [Nathanson’s compression problem](https://arxiv.org/abs/2505.20998), [Zhang’s four-point theorem](https://arxiv.org/html/2610.02216v2), [Shin `7](https://arxiv.org/html/2609.01690v1), [O’Bryant’s Theorem 2](https://arxiv.org/html/2506.20836v2).

## Finite reduction

Write $A=(a_0<\cdots<a_4)$. A balanced relation is an integer vector $z$ with $\sum_i z_i=0$ and $z\cdot A=0$. Its mass is $m(z)=\sum_i z_i^+$. Let $r_h$ be the dimension of the span of relations of mass at most $h$. If $1\le i\le r_h$, let $p_i$ be the least $p$ for which $r_p\ge i$. The distinctness of the marks gives $r_1=0$ and $r_h\le 3$. The span can also be found from equal sums of exactly $h$ marks, since a relation of smaller mass can be padded on both sides by copies of $a_0$.

Shin’s bound gives an integer model with $a_0'=0$ and diameter at most

$$
(4-r_h)h^{3-r_h}\prod_{i=1}^{r_h}p_i
$$

in which every comparison of sums through degree $h$ is preserved. At $h=4$ and $r_4\ge 2$, this is at most 128. At rank zero the triple is $(15,35,70)$. At rank one, let $z$ be the primitive generator of the relation line and $p=m(z)\in\{2,3,4\}$. Within each class of degree-$j$ multisets with equal sum, the exponent vectors form a finite chain of consecutive steps along $z$. Any two exponent vectors in the class differ by an integer multiple of $z$, and the nonnegativity constraints cut out an interval along that line. The edges of all the chains together are the pairs $z^-+w,z^++w$ as $w$ ranges over nonnegative exponent vectors of degree $j-p$. Subtracting edges from vertices gives

$$
|jA|=\binom{j+4}{4}-\binom{j-p+4}{4},
$$

with the second term zero when $j<p$. The three possible rank-one triples are $(14,30,55)$, $(15,34,65)$ and $(15,35,69)$. The table provides bounded witnesses for all four rank-zero and rank-one candidates. Thus a search through diameter 128 suffices both to classify the triples and to certify minimum diameters. Each integer set has a translate with minimum zero and the same diameter.

For the exceptional fibre, the same rank-one argument at degree two implies $r_2\ge 2$ from $|2A|=13$, since ranks zero and one would give 15 and 14 respectively. Consequently $p_1=p_2=2$. At $h=3$, the displayed model bound is at most 24 when $r_3=2$, and at most 12 when $r_3=3$. In the search through diameter 24, every model with $(|2A|,|3A|)=(13,23)$ has rank three. The rank test uses differences against one representative of each equal-sum class, which span all differences in that class. Since compression preserves the degree-three relations, the original set also has rank three. After translating to minimum zero, three independent homogeneous relations determine the other four marks up to a scalar. Hence the ordered model and the original set have identical primitive normalizations. In particular, the primitive diameter is at most 12, and every primitive form is found by the bounded search.

### Proof of the model bound in this setting

Work with four free coordinates $x_1,\ldots,x_4$, with $x_0=0$. For each equal-degree sum comparison up to $h$, impose equality if it holds at the original tuple, and otherwise impose the corresponding weak inequality. This closed cone contains the original translated tuple, which is strict on every constraint designated as an inequality. The comparisons in degree one enforce $0\le x_1\le\cdots\le x_4$, so the cone is pointed and its slice at $x_4=1$ is bounded. The strictly feasible tuple shows that the cone has dimension $4-r_h$ in the subspace cut out by the equality rows.

Choose $r_h$ independent equality rows of masses $p_1,\ldots,p_{r_h}$, successively extending the span as the allowed mass grows. At each vertex of the slice, extend them to three independent homogeneous tight rows. The extension exists because the slice equation and the tight rows together have rank four. Each added row has mass at most $h$. The cofactor vector of the three rows is a nonzero integer vector on the vertex ray, up to sign. Its last coordinate, after choosing its sign, is the absolute determinant after deleting the last column. Before projection, each relation of mass $m$ is a sum of $m$ rows of the form $e_i-e_j$. On projecting to the first three free coordinates, any square minor of such rows has absolute value at most one. Expand a row with at most one nonzero entry, or, if every row has two nonzero entries, use the zero row sums. Multilinearity bounds the last coordinate of the cofactor vector by $h^{3-r_h}\prod_i p_i$.

Choose $4-r_h$ linearly independent vertex rays, whose existence follows because the vertices affinely span the slice. Sum their sign-corrected cofactor vectors. Every equality holds on the sum. A weak inequality could be tight on the sum only if it were tight on all the chosen rays, hence on their span, in contradiction to its strict value on the original tuple. This gives a strictly increasing integer model with the stated diameter bound and the same comparisons, including all ties.

## Reproduce

The checks use Apple Clang 21.0.0 in C++17 mode and CPython 3.14.7, with standard libraries only. Run the following from this directory.

```sh
run_dir=$(mktemp -d)
c++ -O3 -std=c++17 -Wall -Wextra -Wpedantic enumerate.cpp -o "$run_dir/enumerate"
"$run_dir/enumerate" > "$run_dir/spectrum.csv"
cmp spectrum.csv "$run_dir/spectrum.csv"
python3 -I -B verify.py spectrum.csv
python3 -I -B classify_fibre.py > "$run_dir/fibre_13_23.csv"
cmp fibre_13_23.csv "$run_dir/fibre_13_23.csv"
shasum -a 256 spectrum.csv fibre_13_23.csv
```

The C++ loop visits every $0<a_1<a_2<a_3<a_4\le 128$. It constructs degree-specific sums of the first four marks, then adds each admissible multiplicity of the last mark. The Python replay instead iterates diameters in increasing order and computes complete successive sumsets by shifting and unioning integer bit masks. It checks every CSV row against direct multiset sums and compares the full table of minima. The fibre checker visits every $0<a_1<a_2<a_3<a_4\le 24$, computes the counts directly from multisets, and certifies rank three by a nonzero integer minor for each qualifying tuple. All C++ sum indices are in $[0,512]$, and all Python arithmetic uses arbitrary-precision integers.

```text
sets=10668000 triples=129
sets=10668000 triples=129 maximum_minimum_diameter=41
fibres=32 unique_internal_gap=(13,23,32)
sets=10626 classes=16
f731a618b257571d530e039dcbfd5798adb3922812804830dbaaa4cfb20d4c1a  spectrum.csv
a0bf4a5219c135a9b4d17426285e3be91b3afba8bec48af89ddd3f44c8055055  fibre_13_23.csv
```

The classification is an exact computer-assisted result and relies on the finite reduction above and on correct execution of the source. The full replay uses an independent algorithm. The C++ search was also run with AddressSanitizer and UndefinedBehaviorSanitizer through diameter 32, checking 35,960 sets against the Python replay.
