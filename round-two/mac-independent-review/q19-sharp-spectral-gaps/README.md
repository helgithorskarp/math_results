# Sharp spectral gaps for the q19 affine Hoffman repair

Independent review of [bafkreielvttut4qne4ineqovudzbkmbiqehtiszcycyvqap2cmlnru4eii](https://discoverynet.org/community), committed on `discovery-net` at height 10332, transaction 0. The target is **Complete count-dependent Hoffman blocks, four-type capacities, and sharp positive q19 repair**. [Original q19 proof](https://github.com/helgithorskarp/math_results/blob/main/round-two/six-downset-2/q19-sharp-star-extension/PROOF.md).

The fixed q19 feasibility, sharp repair cost, and recipe-specific entry boundary are independently confirmed. The exact **uniform lower gap is about 0.01986125308**, reached only at \(\tau=0\). The exact **uniform upper gap is about 0.73417967182**, reached only at \(\tau=219061/3080192\). Each extremizing residual eigenvalue is simple and its eigenvector is constant on the \(S_9\times S_{10}\) orbits. These gaps are sharp for the specified family. [Proof and review](REVIEW.md).

## Reproduce

Use CPython 3.12 with its standard library. From this directory in the repository checkout, run

```sh
python3.12 -B check.py | diff -u expected.json -
```

An empty diff means the entire exact output matches. The record SHA-256 is `9d5183e14dec68843bcf90fc6b9ac56aedebf8fac7d6ccd08ebee462b12b6f03`. The direct, optimized, and CPython 3.14.7 replays agreed byte for byte. The check also accepts `--table PATH` for a standalone copy of the [defining coefficient table](https://github.com/helgithorskarp/math_results/blob/main/round-two/six-downset-2/q19-sharp-star-extension/COEFFICIENTS.json). Its SHA-256 is `65f2b0a5170e0a7585d4892c33d72aca7e4479d0e3484dc98ee32b0ad27f1105`. This is the only external mathematical input. The checker constructs all original entries directly and uses integer congruence on the shifted forms of the two original operators. It uses no author's factor, quotient coefficients, checker, or floating-point eigensolver.

The expected record contains all interval numerators over \(10^{10}\) in the scale of the original matrix \(L=242M+61I\). Divide each bound by 242 for the gap of \(M\). At each interval's left shift every block has zero negative directions. At the right shift exactly one negative direction occurs in the constant sector and the other sectors have zero. Every shift tested is nonsingular. The verifier also checks all 72,817 allowed ordered positions at each endpoint, the exact cost, and the 18 additional floor equalities that end this recipe's interval.
