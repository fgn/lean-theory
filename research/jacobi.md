# Jacobi and the direction of a question

**Read the first two pages.** Carl Gustav Jacob Jacobi, *Considerationes generales de transcendentibus Abelianis*, 1832, Crelle 9, 394–403. I checked the Latin against Göttingen's scans of [394](https://gdz.sub.uni-goettingen.de/iiif/image/gdz:PPN243919689_0009:00000400/full/950,/0/default.jpg), [395](https://gdz.sub.uni-goettingen.de/iiif/image/gdz:PPN243919689_0009:00000401/full/950,/0/default.jpg), [400](https://gdz.sub.uni-goettingen.de/iiif/image/gdz:PPN243919689_0009:00000406/full/950,/0/default.jpg), [401](https://gdz.sub.uni-goettingen.de/iiif/image/gdz:PPN243919689_0009:00000407/full/950,/0/default.jpg) and [403](https://gdz.sub.uni-goettingen.de/iiif/image/gdz:PPN243919689_0009:00000409/full/950,/0/default.jpg). [Full volume at the article](https://gdz.sub.uni-goettingen.de/de/id/PPN243919689_0009?tify=%7B%22pages%22:%5B400%5D%7D).

## What the evidence supports

**A, explicit mathematical advice in context.** In §1 Jacobi writes “considerari debuit intervallum x ut functio integralis Π(x)”. My translation is “one had to consider the interval x as a function of the integral Π(x).” The sentence follows an explanation of what studying the integral alone failed to reveal. He immediately supplies a reason for changing direction. An elementary instance already works that way. Given an angle, sine is single-valued, has an everywhere convergent series, and makes periodicity easy to express. Trying to recover an unrestricted angle from its sine creates a choice of branches. On p. 395 he relates this change of variable to his own earlier work and credits Abel as well as himself in discussing double periodicity. This is a public explanation of the move. The chronological sequence by which he first thought of it remains uncertain.

**B, a caution about attribution.** The catchphrase “Man muss immer umkehren” is weaker evidence. [Mike Molinsky, *Quotations in Context*, CSHPM Bulletin 59, November 2016, pp. 13–14](https://www.cshpm.org/archives/bulletins/59-2016.pdf#page=13) traces it to [Edward B. Van Vleck, *Current Tendencies of Mathematical Research*, 1916, pp. 1–13](https://doi.org/10.1090/S0002-9904-1916-02863-1). Van Vleck reports hearsay without an underlying citation. This search establishes neither Jacobi's authorship of the maxim nor that 1916 was its first appearance. The different maxim about always generalizing was Van Vleck's own proposal in that address. The skill uses the mathematical argument from 1832.

## A reconstruction with a second turn

| Step | Evidence |
|---|---|
| Original problem | A. Understand addition and transformation properties of integrals involving the square root of a quartic polynomial. |
| Limitation | A. The integral viewed as a function of its endpoint has many values after continuation. |
| Missing question | A. Which direction of dependence exposes a familiar structure? |
| Alternative viewpoint | A. Use the integral as argument. Compare sine with the inverse sine integral on a chosen real branch, then consider continuation. |
| Candidate definitions | A/C. Jacobi writes the inverse in his amplitude notation. In modern terms, for the displayed Legendre integral this gives the Jacobi elliptic function sn with modulus fixed. |
| Failure of a naive extension | C. In higher genus a single scalar inversion generally does not yield the analogous single-valued global description. No claim that Jacobi personally spent time on this exact false start. |
| Decisive example | A. For degree five or six he considers **two** equations, Φ(x)+Φ(y)=u and Φ₁(x)+Φ₁(y)=v. The two endpoints can be permuted. Demanding an intrinsic ordered pair would add a spurious choice. See p. 400. |
| Mature theory | C. The general inversion problem uses a family of integrals and points, with periods and exceptional fibres needing explicit treatment. See [Encyclopedia of Mathematics, Jacobi inversion problem](https://encyclopediaofmath.org/wiki/Jacobi_inversion_problem). The 1832 formulation alone does not establish all the modern global existence and uniqueness statements. |
| Consequence | A/C. Addition of arguments becomes an algebraic question about the resulting functions, §§6–7. This changes which operations one can ask for. No source establishes how surprising the consequence was to him. |

A useful qualification appears on p. 403. Jacobi recommends also looking for a **direct** integration argument, following Lagrange's example. Even this paper gives no reason to invert indiscriminately.

## A research operation with three checks

**D. Reverse the dependency.** For a forward relation R(x,y), hold y fixed. Is the useful answer a unique x, any witness, a whole fibre, a quotient by a symmetry, or a decision that no such x exists? Write which composition can be the identity and on what domain. Compare the work in both directions. An oracle that just solves the original problem for you is a failure.

**D. Repair the inverse.** If the fibre is too large, search for a second measurement that separates only the cases that matter. In the delivery model two observations, the current result and the result after one hypothetical acknowledgement, distinguish all seven reachable memory classes. That gives a way to *discover* the state from tests. It does not reconstruct the raw history.

**D. Reverse the traversal.** A coverage question can start at each required boundary and seek a record. Reverse the incidence relation. Visit each record, identify which obligations it witnesses and inspect the remainder. For equality on full tuples, this reduces to set difference. It fails as a substitute for ordered trace replay, multiplicity or a first-occurrence witness. For arbitrary predicates the reversed relation may be equally costly to enumerate. The [Lean coverage law](../formal/TheoryLab/Coverage.lean) isolates what needs proving, and the [executable experiment](../testbed/coverage.py) checks the finite example. This algorithmic use of inversion is ours. It has no claimed historical connection to model checking.
