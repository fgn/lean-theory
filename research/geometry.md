# How geometry acquired new questions

In 1958 Alexander Grothendieck proposed letting the parameters in a classification problem carry nilpotents. In 1962 a conic showed why a plausible version of his existence conjecture failed. Half a century later Peter Scholze and Jared Weinstein introduced a name for a class of geometric objects, then dropped it when the defining condition turned out to impose essentially no restriction. Both histories suggest an inexpensive question for any proposed definition. **Which example becomes distinguishable, which operation becomes possible, or which false generalization becomes visible?** [Grothendieck, Problem E][edin117] · [Exposé 236, §0(a)][pic236] · [Scholze and Weinstein, p. 152 n. 1][berk152]

**A** marks a mathematician's own report, including retrospective judgments. **B** marks testimony by collaborators or historians. **C** marks mathematical reconstructions and comparisons made from published work. **D** marks proposals for Theory Builder. The nine stages in each case organize the evidence. A decisive example can be decisive for distinguishing definitions today even when we lack evidence that it triggered the historical discovery.

## Alexander Grothendieck

### What a viewpoint adds

**A.** In *Récoltes et Semailles*, Grothendieck distinguishes noticing a missed question, supplying a concept, finding a formulation and discovering a *point de vue fécond* (a fruitful viewpoint). The viewpoint makes several of these intelligible together. He also says that when the pieces fit and he has no publication in view, he sometimes stops before working out a proof. This is testimony about how he allocated attention. Its confidence cannot establish a theorem. [French, “Points de vue et vision”, pp. 31–33][rs31] · [English translation, pp. 44–46 of PDF][rsen]

**A.** In “Erreur et découverte” he calls an assertion a *coup de sonde*, literally a sounding. He will ask an apparently foolish question and write it down before investing much confidence in it. Sometimes that alone shows it false. There are two outcomes worth distinguishing. The assertion may fail while its motivating intuition survives. Or repeated inquiries may converge on an attractive picture with a fundamental mistake, exposed by a discrepancy with a fact or a different trusted picture. In the following section he complains that published accounts obscure this process. [French, part I, §§2–3, pp. 163–166][rs164] · [Alternate French pagination, pp. 156–158][rs156]

**A.** The rising sea is a description of a second timescale. He imagines a hard piece of ground progressively surrounded, isolated and covered. A succession of nearly evident steps can achieve this effect. A few pages later he explicitly warns that his contrast with Serre's more direct approach is incomplete. Serre could sustain a long construction and Grothendieck could leave an idea for others to pursue. [French, pp. 686–693][rs687] · [McLarty, pp. 1–2, translation and historical context][mclarty]

**D.** Keep two records for an important failure. Record the precise false assertion and its witness. Separately record the remaining intuition and a test that could defeat the whole viewpoint. To justify a longer investigation, name the repeated difficulty, prove one reusable intermediate result, and show how it changes a second problem. A larger vocabulary alone earns no credit.

### How the documentary record checks the memoir

**A.** On 28 January 1955 Grothendieck sent Serre a list of paired homology and cohomology comparisons. For one member he knew sufficient conditions for bijectivity. For the other he asked when it held. His existing duality arguments cost assumptions about coefficients and supports that he found unsatisfactory. The same letter reports a reduction of Serre's Künneth question and admits where it stalled. In his 26 February reply Grothendieck challenged extrapolation from degree zero. For a particular neighborhood-limit comparison he gave an interval and a sequence converging to zero, distinguished Čech from singular cohomology, then explicitly set the question aside. The letter continues with a general formulation of a Mittag-Leffler argument Serre had mentioned in a special case. [French letter, pp. 1–3][lettersfr] · [English correspondence, 26 February 1955, p. 12][letters22]

**D.** This suggests a practical way to generate questions. Pair related maps, mark the hypotheses each costs, and test the first degree, dimension or context where the argument for one no longer applies to the other. Give investigators permission to stop after finding a useful boundary.

**A and C.** In *Pursuing Stacks* §119, dated 26 September 1983, Grothendieck records Luc Illusie's skepticism about a proposed computation of the homology of Eilenberg–Mac Lane spaces. He distinguishes a colleague's structural objection from his own small test at $n=1$. That case falls outside simple connectivity, so he explicitly limits its force. Here is the mathematical obstruction in the example. [Notebook, pp. 442–443][ps119]

Multiplication modulo $t^3$ gives the law

$$
(a,b)(a',b')=(a+a',b+b'+aa')
$$

on expressions $1+at+bt^2$. A splitting of the first-coordinate projection must have the form $a\mapsto(a,P(a))$, hence

$$
P(a+a')-P(a)-P(a')=aa'.
$$

An integral-coefficient polynomial satisfying this as a polynomial identity would have twice its quadratic coefficient equal to one, by comparing the $aa'$ terms. Yet $P(a)=a(a-1)/2$ is integer-valued on all integers and satisfies the equation there. The discrete group splits. A polynomial splitting over the integers fails. The proposed repair considers binomial expressions. The calculation does not settle the broader comparison for simply connected spaces. **C.** [The proposed revision continues in §119][ps119]

**D.** Ask what maps the interface admits. A function on concrete values may lack an expression in the required language or fail to extend coherently to other bases. A useful Lean experiment would separate the polynomial identity over `ℤ[X,Y]` from the existence of an integer-valued function on `ℤ`. Quantify over polynomial coefficients for the first statement and functions for the second. Checking a table of values addresses neither universal claim.

### From schemes to relative questions

**B and C.** Grothendieck's recollection of the simplicity of schemes needs context. Serre's coherent sheaves, Chevalley's systems of local rings and several contemporaneous proposals supplied real alternatives. Cartier recalls having an equivalent definition available, then restricting his dissertation framework to keep the exposition manageable. The introduction to *Éléments de géométrie algébrique* explicitly credits Serre and Chevalley. Grothendieck and Jean Dieudonné organized a systematic language in which affine pieces come from arbitrary commutative rings and morphisms to a base are part of the data. In the terminology of the 1960 text, look for *préschémas* where a modern reader might expect schemes. [EGA I, introduction and ch. I §§1, 2.5, 3][ega] · [Cartier, §§4–5 and n. 29][cartier] · [McLarty, pp. 12–20][mclarty]

**C.** Over a field $k$, the equations $x=0$ and $x^2=0$ have identical solutions in every extension field. In the dual numbers $k[\epsilon]/(\epsilon^2)$, the second admits $x=\epsilon$ and the first does not. This is a reconstruction of what a richer test object reveals. In a family $X\to S$, a parameter change $T\to S$ gives $X_T=X\times_S T$. Asking for an answer compatible with every subsequent parameter change imposes coherence that no list of ordinary pointwise answers can certify. For Grothendieck's own statement about nilpotent parameters, read [the Edinburgh lecture, p. 117][edin117].

## Historical reconstruction 1. Which Picard functor can a scheme represent?

A line bundle is a locally free sheaf of rank one. One can picture a family of one-dimensional vector spaces locally equivalent to the trivial family. Its isomorphism class is an element of the Picard group. Representing a functor $F$ means finding one object $P$ such that maps $T\to P$ over the base correspond naturally to elements of $F(T)$. The qualification “naturally” makes maps between parameter spaces part of the question.

| Stage | Reconstruction and evidence |
| --- | --- |
| Original problem | **A.** Problem E in the 1958 Edinburgh lecture asks for a relative Picard object controlling line bundles on products with variable parameter schemes. Grothendieck expressly leaves the precise definition open. [p. 117][edin117] |
| Existing limitations | **A/C.** Classifying line bundles over a field omits infinitesimal families. Even the direct assignment $T\mapsto\mathrm{Pic}(X_T)$ fails locality in general. With $X=S$, a nontrivial line bundle on $T$ becomes trivial on an open cover, so its class and the trivial class agree locally. [Exposé 232, §1][pic232] |
| Missing question | **C.** What must count as the same family, and over which covers must compatible local classes determine a unique global class? A representable functor must pass this test. |
| Alternative viewpoint | **A/C.** Let the parameter vary, remove twists pulled back from the parameter, then study descent. Descent asks whether local data agreeing on overlaps actually come from global data. [Exposé 232, §§1–2][pic232] |
| Candidate definitions | **C.** Compare the absolute assignment, its quotient by the image of $\mathrm{Pic}(T)$, and the sheaves associated to the latter for Zariski, étale and faithfully flat quasi-compact covers. Under the main theorem's assumptions the last two agree. A section can remove further differences. [Kleiman, pp. 20–21][klein] |
| Failed approaches | **A.** In February 1962, Remark 5.2 entertained existence under properness, flatness and a condition on functions on fibers. By May he reported Mumford's counterexample. Over $\mathbb R[[t]]$, the conic $x^2+y^2=tz^2$ acquires two geometric components in the special fiber. After complex base extension the Picard object exists, but its descent datum is ineffective among schemes. The conjugation action exchanges points with no common affine neighborhood. [§5.2][pic232] · [§0(a)][pic236] · [erratum, p. 303][picerr] |
| Decisive example | **C.** A separate, simpler conic distinguishes the *functors*. On $u^2+v^2+w^2=0$ over $\mathbb R$, the degree-one class on its complexification (a projective line) is invariant on the overlap of the complex cover. It supplies an étale-local class. A real line bundle of degree one would give an effective divisor of degree one by Riemann–Roch, hence a real point, impossible here. [Kleiman, p. 21][klein] |
| Mature theory | **C.** Exposé 232, Theorem 3.1, gives existence for a projective flat morphism of locally Noetherian schemes with integral geometric fibers. Mumford's degenerating conic violates this last hypothesis. The fixed real conic satisfies it. A point of the representing scheme need not supply an actual line bundle over the same field. [pp. 148–149][pic232] |
| Unexpected consequences | **A/B.** The family formulation reaches generalized Jacobians outside abelian varieties and nonreduced Picard schemes even for smooth examples in positive characteristic. Grothendieck later credits Artin with obtaining tractable representability criteria in the wider setting of algebraic spaces. [Remark 5.3][pic232] · [Kleiman, pp. 24–25][klein24] · [Grothendieck, 1972, §10(c)][themes] |

**Limits of the record.** The two conics answer different questions. One separates definitions by changing the covers. The other defeats an existence claim after a definition has been chosen. Kleiman's exposition supplies the convenient first test. The 1962 documents establish the revision to the existence claim. They do not give a complete chronological list of candidate functors.

**D.** In a program verifier, two locally valid certificates may disagree on a shared hidden choice. For example, each of $x=0$ and $x=1$ has a witness over the integers. Their conjunction with one shared $x$ has none. Ask separately whether local answers agree after restriction, whether a single witness realizes them, and whether the target language can express it. The analogy concerns the obligations. It gives no descent theorem for software.

## Historical reconstruction 2. What should count as local in the Weil programme?

For a variety over a finite field, count its points over each finite extension. Points defined over the extension of degree $r$ are fixed by the $r$th power of Frobenius. A cohomological trace formula would turn this counting problem into linear algebra. The choice of cohomology and the properties of that linear action were both substantial problems.

| Stage | Reconstruction and evidence |
| --- | --- |
| Original problem | **B/C.** Weil's 1949 conjectures relate point counts, a zeta function and topology. One target is to control the absolute values of Frobenius eigenvalues for smooth projective varieties. [McLarty, pp. 2–5][mclarty] · [Deligne, §§1.1–1.7][weil] |
| Existing limitations | **A.** Grothendieck's 1958 lecture expressly distinguishes the successes of coherent sheaf cohomology from what was needed for Weil's problem. Ordinary Zariski neighborhoods miss covers that should trivialize certain bundles. [Edinburgh, pp. 103–104][edin104] |
| Missing question | **A/B.** Serre proposed allowing local triviality after unramified coverings. Could a notion of locality that captures the correct first cohomology also yield higher groups with the desired properties? Illusie reports Serre's skepticism about that extension. [SGA 4, VII §2.1][sga7] · [Illusie, pp. 1–2][ill] |
| Alternative viewpoint | **C.** A site specifies test objects, maps and covers. A sheaf assigns compatible data with unique gluing along covers. A Grothendieck topos is a category equivalent to the category of sheaves of sets on such a site, with suitable size conventions. One can change locality without trying to add ordinary open subsets to the original point set. [SGA 4, IV §§0–1][sga4] |
| Candidate definitions | **B/C.** Compare Zariski-local triviality, Zariski-locally becoming trivial on a finite étale cover, and triviality on an arbitrary jointly surjective étale family. Illusie points to Raynaud's examples separating the latter two. A second issue is closure under operations. Direct images can take locally constant sheaves outside that class, motivating constructible sheaves, which allow suitable stratification. [Illusie, pp. 1–3 and n. on p. 1][ill] |
| Failed approaches | **A.** In April 1964 Grothendieck told Serre that an attempted reduction relying only on the Riemann hypothesis for curves would not work in its original form. He retained a question about Frobenius eigenvalues on Lie algebras of certain analytic quotients of the fundamental group and suspected that geometric origin imposed extra conditions. This was his diagnosis of a strategy. He did not prove an impossibility theorem. [Letter of 2 April, pp. 167–168][letter167] |
| Decisive example | **B.** Illusie names two tests. Compare with Betti cohomology over the complex numbers. Also compute the cohomology with $\mathbb Z/n$ coefficients of affine $d$-space minus the origin over an algebraically closed field, with $n$ invertible. It should agree with that of a sphere of dimension $2d-1$. The second test asks for the right answer on an object that can live in positive characteristic. [p. 4][ill4] |
| Mature theory | **B/C.** Artin's 1962 seminar and joint work with Grothendieck established a usable theory with torsion coefficients. Giraud and Verdier contributed to the foundations. For $\ell$ distinct from the characteristic, the resulting $\ell$-adic theory underlies the trace formula. Deligne completed the eigenvalue argument using additional estimates. [Illusie, pp. 3–5][ill] · [Deligne, §§1, 3, 6–7][weil] |
| Unexpected consequences | **B.** Illusie traces a condition used in the affine Lefschetz theorem to the later theory of perverse sheaves. A condition inside a proof became an object of subsequent research. [Illusie, p. 4][ill4] |

**Limits of the record.** Illusie carefully qualifies the date of the initial insight and offers his own explanation for Grothendieck's optimism. In the Edinburgh text Grothendieck credits Serre and says he has yet to pursue the proposed theory seriously. The record supports a prolonged collaboration and a gap between a promising first test and a workable higher theory. [Edinburgh, p. 104][edin104] · [Illusie, §1][ill]

**A/B/C.** The surrounding theory did not eliminate every hard step. Dwork obtained rationality by a different, $p$-adic route. Deligne used the étale theory and bypassed the proposed route through the standard conjectures. Grothendieck's 1972 survey distinguishes rigorous constructions of motives from conjectural properties of the common structure sought behind different cohomologies. He even considered writing a deliberately conjectural book. A definition, its hoped-for consequences and a proof strategy have different evidential status. [Deligne, §1.2][weil] · [Gowers, p. 14][gowers] · [Grothendieck, §§9 and 10(j)][themes]

**A/C.** There are also two senses of “universe” worth keeping apart. The topos generalizes space by means of localization. A Grothendieck universe is set-theoretic machinery for controlling size when manipulating categories. Grothendieck gives the latter purpose explicitly. In the same seminar where the authors propose expanding topology, they advise a reader interested solely in étale cohomology that much of the general exposition can be skipped. [1972 survey, §4(a)][themes] · [SGA 4, IV §§0.4–1.1][sga4]

**D.** Before expanding a theory, ask for a reason to expand it. One such reason is a required operation whose output escapes the present class. Identify the smallest enlargement for which the next two operations make sense, and ask whether a direct route solves the original task at lower cost. A general theory may still be useful even when its authors' chosen route to one application fails.

### A programme that began with a surprising connection

**A.** In the 1984 *Esquisse d'un programme*, Grothendieck describes the impact of relating finite oriented maps to algebraic curves and coverings of the projective line branched only over $0,1,\infty$. The arithmetic of apparently simple drawings changed the direction of his work. The action of the absolute Galois group of $\mathbb Q$ suggested questions about which drawings are conjugate. He and Jean Malgoire examined low-degree examples. His doubts there about a uniform computer method are personal judgments. The text gives no lower bound. [§3, pp. 246–248 in translation][sketch]

**D.** This challenges a strict requirement that every discovery begin with an application already known to be hard. A surprising transformation can generate the application. Spend a small, bounded investigation on one pair of examples, ask which transformations preserve their observed agreement, and promote the question if it distinguishes competing accounts or predicts a new case.

## Peter Scholze

### A name, a mathematical condition and a usable theory

**A.** In his message reproduced with permission by Michael Harris, Scholze recalls a tentative concept of diamonds, a search of months or perhaps a year for a name, then another two or three years selecting the definition among close alternatives. The name let him think and communicate. He describes finding definitions as the principal difficulty in writing the paper. His last sentence specifies the harder search upstream, to “detect the correct problems where progress will require the isolation of a new key concept.” [Harris, final three paragraphs of the draft, 2 June 2018][harris]

**A, reported through an interviewer.** In a later interview with Maria Yakerson, as quoted by Konstantin Kakaes, Scholze gives two criteria for definitions. They should make interesting theorems easy to state and easy to prove. Those are separable tests. He also told Erica Klarreich that he learned by working backward from difficult mathematics, including Wiles's work, and wanted to understand the recurring power of infinite towers in arithmetic. [Yakerson interview as excerpted in Kakaes][kakaes] · [Klarreich, 2016, paragraphs on Wiles and towers][klarreich]

**D.** A useful candidate problem exposes a gap between a familiar successful example and the next required operation. Ask for the smallest variant of the definition on either side of that gap and predict a different outcome for each. Check the easiest theorem on ordinary inputs, the theorem that motivated the concept, and a new application selected independently. Preserve an alternate formulation when it makes one of those proofs shorter even if it defines the same objects. Avoid treating the difficulty of any arbitrary unsolved problem as evidence that it needs a new definition.

## Historical reconstruction 3. What can cross a change of characteristic?

| Stage | Reconstruction and evidence |
| --- | --- |
| Original problem | **A.** Scholze sought a route to the weight-monodromy conjecture for varieties over local fields of characteristic zero with residue characteristic $p$. It predicts weights of Frobenius on the graded pieces of a filtration on cohomology. The equal-characteristic case supplied a target for reduction. [Perfectoid spaces, §1][perfectoid] · [Fargues and Scholze, §I.11][fs] |
| Existing limitations | **C.** A mixed-characteristic field and a field of characteristic $p$ cannot be isomorphic as fields. The Fontaine–Wintenberger comparison of absolute Galois groups for relevant towers suggests that some information survives. A geometric application requires more. [Theorem 1.1 and discussion][perfectoid] |
| Missing question | **C.** Can a comparison for fields be extended to algebras and spaces in a way that preserves the étale data used by the proof? If the original variety does not transfer exactly, what weaker comparison suffices? |
| Alternative viewpoint | **C.** Pass to a suitable infinite tower and its completion. Tilt in the perfectoid category. The example $K\langle T^{1/p^\infty}\rangle$ tilts to the analogous algebra over $K^\flat$. This makes the role of adjoining compatible roots explicit. [Definitions 1.2, 1.6 and Theorem 1.7][perfectoid] |
| Candidate definitions | **C.** In the 2012 setting, take a complete field with nondiscrete rank-one valuation and surjective Frobenius on its power-bounded elements modulo $p$. For a Banach algebra over it require the power-bounded elements to be bounded and the same Frobenius surjectivity. For a test contrast, the ordinary Tate variable $T$ in a single-variable Tate algebra over such a mixed-characteristic field has no $p$th root modulo $p$ there, by comparing exponents. |
| Failed approaches | **A.** Scholze reports a previous purported full proof with a fatal error that persuaded other mathematicians. He gives too little detail to identify its error with the following obstruction. Separately, the published paper reports that a finiteness hypothesis in some early arguments became dispensable after Kedlaya suggested a limit argument. [2020 account, §6][lte] · [2012 paper, pp. 251–252][perfectoid] |
| Decisive example | **C.** Pulling back even the line $x_0+x_1+x_2=0$ along the comparison of projective spaces leads to an inverse limit involving $x_0^{p^m}+x_1^{p^m}+x_2^{p^m}=0$. The naïve expectation of another ordinary algebraic hypersurface fails. The proof uses a small neighborhood with the same cohomology and finds an algebraic hypersurface inside its preimage by approximation. [p. 251, Lemma 1.16][perfectoid] |
| Mature theory | **C.** Tilting gives equivalences for perfectoid algebras over the chosen fields and for the relevant étale sites. In the hypersurface sketch an injection on cohomology is enough. Theorem 1.15 proves weight-monodromy for geometrically connected proper smooth varieties that are set-theoretic complete intersections in projective smooth toric varieties over a characteristic-zero local field. The approximation step accounts for the complete-intersection restriction of this argument. [Theorems 1.7, 1.12–1.15 and §9][perfectoid] |
| Unexpected consequences | **A.** Fargues and Scholze recall adjacent talks in Princeton in March 2011 that exposed the infinite-level Lubin–Tate tower as perfectoid. This redirected attention to an isomorphism of towers as an isomorphism of perfectoid spaces. This transfer was already developing before publication. [§I.11, pp. 39–40][fs] |

**Limits of the record.** The expository line example explains why a proof needs approximation. Neither that example nor the root test establishes the order in which the definitions were discovered. The unpublished faulty proof, the redundant finiteness condition and the obstacle to exact pullback have distinct evidential status.

**D.** Write down four pieces before accepting a proposed transport. What is enlarged or completed? On exactly which class is there an equivalence? Which observation of the original object survives, in which direction? What extra hypothesis makes the return argument work? For example, an overapproximation containing every concrete trace can certify universal safety if the observation is preserved. Its counterexample may be spurious. To report a violation, reconstruct one concrete trace. Charge for the conversion and the witness check.

## Historical reconstruction 4. Diamonds and a test for redundant concepts

| Stage | Reconstruction and evidence |
| --- | --- |
| Original problem | **A.** Scholze sought a mixed-characteristic version of constructions using moduli of shtukas, geometric objects with modifications at varying positions. Fargues proposed a geometric formulation of local Langlands on the Fargues–Fontaine curve. This demanded a setting where the relevant moduli and cohomological operations made sense. [§I.11, pp. 40–41][fs] · [Berkeley Lectures, §1.2][berk] |
| Existing limitations | **A/C.** Treating the bundle stack as if ordinary algebraic geometry already applied left essential constructions unjustified. Even expressing several independent positions over the same prime needed a suitable product. [§I.11][fs] · [Lectures 1, 8 and 11][berk] |
| Missing question | **A/C.** What do we learn by allowing maps from perfectoid test spaces? Can this recover existing étale geometry and also admit the new moduli objects? |
| Alternative viewpoint | **C.** Work with sheaves on perfectoid spaces in characteristic $p$. For instance, the test values of $\mathrm{Spd}\,\mathbb Q_p$ encode untilts over $\mathbb Q_p$. A product can record more than one such choice. [Lectures 8–10][berk] |
| Candidate definitions | **C.** Definition 11.1 presents a diamond as a pro-étale sheaf $X/R$, where a perfectoid space represents $X$, and $R$ is a representable equivalence relation with pro-étale projections. Proposition 1.21 characterizes the same class among v-sheaves by admitting a surjective quasi-pro-étale map from a perfectoid space. The second characterization uses a finer topology for descent. [2017 definition][diamond1] · [Revised paper, §§1, 11][diamond] |
| Failed approaches | **A/C.** The Berkeley authors recall introducing “v-diamonds” and abandoning the term. For a small v-sheaf $F$ covered by a diamond $X$, the relation $X\times_F X$ is already a diamond. The expected extra condition adds essentially nothing in that setting. This does **not** make every small v-sheaf a diamond. [Proposition 17.2.2 and footnote 1][berk152] |
| Decisive example | **C.** Conversely, spatiality adds a real restriction. A quasi-compact, quasi-separated diamond can have any compact Hausdorff space as its underlying space. Take $[0,1]$. A quasi-compact open subset is closed, hence cannot give the required basis on this connected interval. The associated diamond is not spatial. [Definition 17.3.1 and Remark 17.3.6][berk152] |
| Mature theory | **C.** Theorem 1.5 recovers the étale site of an analytic adic space over $\mathbb Z_p$ through its associated diamond. Bounded affine Grassmannians supply demanding positive examples. The six operations for torsion coefficients come with specific hypotheses on maps. [§1, especially Theorem 1.5][diamond] · [Berkeley Lectures, Theorem 19.2.4][berk19] |
| Unexpected consequences | **A.** The usefulness of descent to profinite collections of points surprised Scholze. He and Fargues describe a subsequent exchange of ideas with condensed mathematics, including the treatment of coefficients. [§I.11, pp. 41–43][fs] |

**A/C.** Fargues and Scholze say the basic idea came quickly. The longer search reported to Harris concerns the definition. The 2017 preprint and 2026 revision agree on Definition 11.1. The 2020 *Berkeley Lectures* revise the 2014 course. These sources identify one discarded nearby term and several useful distinctions. They do not give the list of private variants or establish that a specific known alternate characterization was tried and rejected. [Original and revised versions][diamondversions] · [Berkeley foreword][berk] · [Harris][harris]

**D.** Test names in both directions. For a proposed restriction, find an excluded object satisfying all the other conditions, or try to prove the restriction automatic. For a suspected synonym, try two independent proof tasks before removing an equivalent formulation. If it helps, export a characterization lemma. A memorable name is useful even before precision, provided it does not silently acquire the status of an axiom.

### Condensed mathematics and a missing observer

**A/B.** Scholze says he and Bhargav Bhatt already had the unnamed definition in 2013. He had not appreciated how much topology it retained. He credits Dustin Clausen, who came to Bonn in 2018, with convincing him of its importance. Clausen describes the project as integrating linear algebra and topology at the foundations. Clark Barwick and Peter Haine record an independent route to closely related pyknotic objects and explicitly acknowledge Clausen's prior insight. There are differences of size conventions. This is strong counterevidence to a universal order of discovery. A formal definition can precede both its name and a clear sense of what it is good for. [Scholze, after Definition 2.1][lte] · [Clausen, IHES interview][clausen] · [Barwick and Haine, §0.3][pyk] · [Condensed lectures, Remark 1.5 and n. 2][cm]

**A/C.** The opening problem of the 2019 Bonn lectures is how to do algebra with topology. The continuous identity from the discrete real additive group to the usual real additive group is bijective. Its inverse is discontinuous. In topological abelian groups it has zero kernel and cokernel, which an abelian category cannot allow for a nonisomorphism. The lectures require both groups and the map to survive. That forces a search for a place to record the missing defect. [Lecture I, pp. 6–9][cm]

A profinite set is an inverse limit of finite discrete sets. With the size conventions in the lectures, a condensed set is a sheaf on profinite sets for finite jointly surjective covering families. A topological space $X$ supplies sets of continuous maps $S\to X$ with coherent restriction. The comparison is fully faithful on the appropriate compactly generated domain. The size and domain qualifications matter. [Definition 1.2, Example 1.3, Remark 1.4, Proposition 1.7 and Warning 2.14][cm]

**C.** Example 1.9 computes the condensed cokernel $Q$ by

$$
Q(S)=C(S,\mathbb R)/C_{\mathrm{loc.const.}}(S,\mathbb R).
$$

The formula uses a cohomology vanishing result. It is unsafe to assume every sheaf cokernel is computed pointwise. At a single point $Q$ vanishes. On the profinite convergent sequence $S=\mathbb N_{\ge 1}\cup\{\infty\}$, take $f(n)=1/n$ and $f(\infty)=0$. This is continuous and fails local constancy at infinity, so its class is nonzero. Even testing **every finite discrete parameter** would miss it. [Example 1.9 and Theorem 3.2][cm]

**D.** This suggests a different experiment from increasing the number of pointwise tests. Test a family and the transitions between its members. For example, a summary that records the set of outputs possible at each request cannot distinguish a hidden bit chosen once per session from a bit chosen independently for each request. The two-request observation “can the outputs differ?” separates them. Retain the single-request theorem with its original scope. Require a fresh proof before extending it to sessions. The finite trace is an engineering analogy. It cannot certify continuity or replace the infinite profinite test above.

### What the Liquid Tensor Experiment actually tested

**A/B.** Scholze proposed a difficult vanishing theorem crucial for applications to real functional analysis. His 2020 account describes doubts about the proof, particularly quantitative bounds with alternating quantifiers. In 2021 he reported that the part he worried about had been verified. A subtle issue was that an infimum for a quotient norm might not be attained. He also credits Johan Commelin with finding a simpler explicit complex after isolating the structural properties of a resolution actually used by the argument. Formalization exposed both a missing justification and dispensable machinery. The team announced completion of the full challenge in July 2022. [Challenge, §§6–7][lte] · [Six-month report, questions on imprecision and mathematical discoveries][ltehalf] · [Completion announcement][ltedone]

**B/D.** Adam Topaz subsequently describes an additional examples directory for checking the definitions themselves. A theorem asserting vanishing would be worthless if its central functor were accidentally always zero. For Theory Builder, give a separate reader one positive and one nontrivial negative example derived from the domain contract. Check those examples against the actual exported definitions, then inspect the theorem and its dependencies. The experiment demonstrates the value of checking particular difficult arguments and their interpretation. It does not show that formalizing every early intuition improves discovery, or that condensed mathematics should replace every use of topology. [Topaz, opening discussion and examples][lteexamples]

## Decisions suggested by these histories

**D.** The following procedures are proposals. None of the histories estimates an effect size for AI-assisted research.

| Trigger | Next experiment | Retain the change only if |
| --- | --- | --- |
| The same distinction is reconstructed repeatedly | Vary the base or parameter, specify how answers restrict and compare a pair of successive changes with their composite. | A previously hidden distinction is observable or repeated compatibility proofs become one reusable law. |
| A definition feels inevitable | Remove one condition and try to construct an excluded example. Try independently to derive the condition from the others. | The condition excludes a case that matters, or an equivalent presentation makes a real application easier. |
| A result holds everywhere locally | Compare answers on overlaps. Try to reconstruct a global witness and then to express that witness in the required representation. | The intended conclusion follows at the stated level. Compatibility, existence and expressibility are separate claims. |
| A transport solves a nearby problem | State the comparison map and direction of implication. Run a small case in which the full object fails to translate. | The preserved observation still entails the requested result, with explicit costs and hypotheses. |
| Formal proof becomes unexpectedly difficult | Mark the first unsupported implication. Distinguish missing library support from a wrong bound, a missing hypothesis and an unnecessarily rich prerequisite. | A repaired statement preserves the original task or a scoped failure is recorded. Any abstracted prerequisite has a checked instance. |

### Challenge to the premise

**D, explicitly speculative.** A Grothendieck-inspired objection to a fixed sequence of question, definition, proof and application is that the chosen notion of family can change all four. A Scholze-inspired objection to an unconstrained search for definitions is that nearby candidates may be indistinguishable until a difficult application is attempted. These extrapolations from their writings are mine. Neither author was commenting on this AI workflow.

A different architecture could keep a single evolving collection of examples, maps and compatibility failures. When two examples agree under all current tests, ask what change of context separates them. When a distinction survives, ask whether any client needs it. Construct a general object only after a recurring obstruction appears. Compare this cheaper method against independent theory builders at equal cost. Give both the same original obligations and reserve a new change of context for evaluation. Count correctly resolved new obligations, false extrapolations, effort and the cost of translating back. The open question is whether a common collection of examples accelerates learning enough to justify the risk of making every investigator share the same blind spots.

## Annotated reading list

For a short reading path, start with Grothendieck's [notebook counterexample][ps119], the [first page of the May 1962 correction][pic236], [Scholze's message][harris] and [Fargues and Scholze's history][fs]. Read the two [accounts of formalization][ltehalf] [and definition auditing][lteexamples] together.

### Grothendieck in his own words

- Alexander Grothendieck, [*Récoltes et Semailles*, introductory §6][rs31], [part I §§2–3][rs164] and [the rising sea and its qualifications][rs687]. Mid-1980s manuscript, pagination of the Mateo Carmona text. The 2022 Gallimard edition has different pagination. The [English rendering of the viewpoint passage][rsen] is useful beside the French. The short glosses above are translated from French.
- Alexander Grothendieck and Jean-Pierre Serre, [*Correspondance Grothendieck–Serre*, edited by Pierre Colmez and Serre, 2001][lettersfr]. The linked French sample includes the letter of 28 January 1955. The [English text, foreword][lettersfore] warns that Serre selected the letters and that telephone conversations in Paris left gaps. The English PDF has its own pagination, used above for the [February][letters22] and [April][letter167] letters.
- Grothendieck, [*The cohomology theory of abstract algebraic varieties*][edin104], Edinburgh 1958, proceedings 1960, pp. 103–118. Contrast the programmatic opening with [Problem E][edin117], which predicts usefulness while withholding a definition.
- Grothendieck, [*Esquisse thématique des principaux travaux mathématiques*][themes], 1972, §§4(a), 9, 10(c), 10(j). A compact, unusually frank inventory of conceptual gains and limits. [Montpellier archive catalogue and date][themesdate].
- Grothendieck, [*Pursuing Stacks*, §119][ps119], notes of 1983, 2021 transcription by Mateo Carmona with Ulrik Buchholtz. Read the opening two pages of the entry before looking at later mathematical accounts.
- Grothendieck, [*Esquisse d'un programme*][esquisse], 1984, published 1997. [English §3, pp. 246–248][sketch] links a concrete discovery to questions about Galois orbits.

### Geometric definitions, comparisons and independent histories

- Grothendieck with Jean Dieudonné, [*Éléments de géométrie algébrique I*][ega], 1960, introduction and ch. I §§1–3. Gives both intellectual debts and the relative language.
- Grothendieck, [Bourbaki 232][pic232], February 1962, §§1–3, 5, [Bourbaki 236][pic236], May 1962, §0(a), and [correction][picerr]. Read these in order to see the conjecture change. Steven Kleiman, [*The Picard Scheme*][klein], 2014, pp. 20–25, adds examples that separate the definitions.
- Michael Artin, Grothendieck and Jean-Louis Verdier, *SGA 4*, seminar 1963–64, vols. I–II published 1972. [Exposé IV, §§0–1][sga4] defines the topos. [Exposé VII, §2.1][sga7] explains the first-cohomology criterion.
- Pierre Deligne, [*La conjecture de Weil I*][weil], 1974, pp. 273–307, §§1, 3, 6–7. Read alongside W. T. Gowers, [*The work of Pierre Deligne*][gowers], 2013, p. 14, for the difference between the intended and successful routes.
- Luc Illusie, [*Grothendieck et la cohomologie étale*][ill], 2014, pp. 175–192 in *Alexander Grothendieck, A Mathematical Portrait*. The opening four pages of the linked text are particularly useful for how candidate cohomologies were tested.
- Pierre Cartier, [*A Mad Day's Work*][cartier], 2001, §§4–5, and Colin McLarty, [*The Rising Sea*][mclarty], draft dated 24 May 2003, pp. 1–2 and 12–20. Both complicate a single-inventor history.

### Scholze, collaborators and definition design

- Peter Scholze, [personal message reproduced by Michael Harris][harris], 2 June 2018, end of the draft. The introductory article and comments carry different evidential weight.
- Laurent Fargues and Scholze, [*Geometrization of the local Langlands correspondence*][fs], 2021, revised 2024, §I.11, pp. 39–43. The first footnote of the introduction cautions against reading its exposition as chronology. The later section records changes of mind, unsuccessful attacks and collaboration.
- Scholze, [*Perfectoid spaces*][perfectoid], 2012, pp. 245–252 and §9. The elementary line and acknowledgment of an earlier finiteness assumption are easy to miss. Erica Klarreich, [*The Oracle of Arithmetic*][klarreich], 28 June 2016, reports Scholze's explanation of the motivating tower phenomenon.
- Scholze, [*Étale cohomology of diamonds*][diamondversions], 2017, revised 2026. Compare [v1, Definition 11.1][diamond1] with [v4, Definition 11.1 and §1][diamond]. Scholze and Jared Weinstein, [*Berkeley Lectures on p-adic Geometry*][berk], 2020, Lectures 8–11, 17, 19. The [footnote in §17.2][berk152] and [Theorem 19.2.4][berk19] pair a discarded name with a hard application.
- Scholze on joint work with Dustin Clausen, [*Lectures on Condensed Mathematics*][cm], 2019, revised May 2026, Lectures I–III. Compare [Clausen's IHES interview][clausen], 1 October 2023, and Clark Barwick and Peter Haine, [*Pyknotic objects, I*][pyk], 2019, §0.3. Together they show why distinctions in historical credit and set-theoretic scope matter.
- Konstantin Kakaes, [*Two Researchers Are Rebuilding Mathematics From the Ground Up*][kakaes], 20 May 2026, passage just before “Building on a Foundation of Dust”. Source for the reported criterion from [Maria Yakerson's 2021 interview][yak]. The video itself was inaccessible in this review, so the criterion is paraphrased from the published excerpt.

### Formalization and semantic checks

- Scholze, [*Liquid tensor experiment*][lte], 5 December 2020, §§2, 6–7, and [six-month report][ltehalf], 5 June 2021. What the author doubted, what a formalizer changed and what remained.
- Mathlib community, [completion report][ltedone], 15 July 2022. Adam Topaz, [*Definitions in the liquid tensor experiment*][lteexamples], 14 October 2022. A particularly useful model for an independent review of a verified statement.

[rs31]: https://webusers.imj-prg.fr/~leila.schneps/grothendieckcircle/RetSbis.pdf#page=31
[rs164]: https://webusers.imj-prg.fr/~leila.schneps/grothendieckcircle/RetSbis.pdf#page=164
[rs156]: https://www.la-plateforme-stevenson.org/v3/_media/connaissance/comprendremulti/pdf441_grothendieck_recoltes_et_semailles.pdf#page=156
[rs687]: https://webusers.imj-prg.fr/~leila.schneps/grothendieckcircle/RetSbis.pdf#page=687
[rsen]: https://www.ucw.cz/~ps/grothendieck/grothendieck-harvests-lisker1.pdf#page=44
[lettersfr]: https://smf.emath.fr/sites/default/files/2023-03/smf_doc-math_2__sample.pdf#page=13
[lettersfore]: https://csg.igrothendieck.org/wp-content/uploads/2025/06/G96d.pdf#page=7
[letters22]: https://csg.igrothendieck.org/wp-content/uploads/2025/06/G96d.pdf#page=22
[letter167]: https://csg.igrothendieck.org/wp-content/uploads/2025/06/G96d.pdf#page=177
[ps119]: https://arxiv.org/pdf/2111.01000v2#page=453
[edin104]: https://webusers.imj-prg.fr/~leila.schneps/grothendieckcircle/CohomologyVarieties.pdf#page=2
[edin117]: https://webusers.imj-prg.fr/~leila.schneps/grothendieckcircle/CohomologyVarieties.pdf#page=15
[themes]: https://csg.igrothendieck.org/wp-content/uploads/2024/10/U10.2.pdf
[themesdate]: https://csg.igrothendieck.org/unpublished-works/
[sketch]: https://webusers.imj-prg.fr/~leila.schneps/grothendieckcircle/EsquisseEng.pdf#page=10
[esquisse]: https://doi.org/10.1017/CBO9780511758874.003
[ega]: https://www.numdam.org/item/PMIHES_1960__4__5_0/
[pic232]: https://www.numdam.org/article/SB_1961-1962__7__143_0.pdf
[pic236]: https://www.numdam.org/article/SB_1961-1962__7__221_0.pdf#page=2
[picerr]: https://www.numdam.org/item/SB_1961-1962__7__303_0.pdf#page=2
[klein]: https://arxiv.org/pdf/1402.0409#page=20
[klein24]: https://arxiv.org/pdf/1402.0409#page=24
[sga4]: https://www.cmls.polytechnique.fr/perso/laszlo/sga4/SGA4-1/sga41.pdf#page=185
[sga7]: https://www.cmls.polytechnique.fr/perso/laszlo/sga4/SGA4-2/sga42.pdf#page=242
[ill]: https://www.imo.universite-paris-saclay.fr/~luc.illusie/Grothendieck_etale.pdf
[ill4]: https://www.imo.universite-paris-saclay.fr/~luc.illusie/Grothendieck_etale.pdf#page=4
[weil]: https://www.numdam.org/article/PMIHES_1974__43__273_0.pdf#page=2
[gowers]: https://abelprize.no/sites/default/files/2021-04/Abelprisen%202013%20The%20work%20of%20Pierre%20Deligne%20W%20T%20Gowers%20En_0.pdf#page=14
[cartier]: https://williamstein.org/sga/from_grothendieck.pdf#page=10
[mclarty]: https://www.cse.iitk.ac.in/users/nitin/courses/CS688-2022-23-II/pdfs/the-rising-sea.pdf
[harris]: https://mathematicswithoutapologies.wordpress.com/2018/06/02/is-the-tone-appropriate-is-the-mathematics-at-the-right-level/
[kakaes]: https://www.quantamagazine.org/two-researchers-are-rebuilding-mathematics-from-the-ground-up-20260520/
[yak]: https://www.youtube.com/watch?v=HYZ3reRcVi8
[klarreich]: https://www.quantamagazine.org/peter-scholze-and-the-future-of-arithmetic-geometry-20160628/
[perfectoid]: https://www.numdam.org/article/PMIHES_2012__116__245_0.pdf
[fs]: https://arxiv.org/pdf/2102.13459v4#page=39
[berk]: https://people.mpim-bonn.mpg.de/scholze/Berkeley.pdf
[berk152]: https://people.mpim-bonn.mpg.de/scholze/Berkeley.pdf#page=162
[berk19]: https://people.mpim-bonn.mpg.de/scholze/Berkeley.pdf#page=183
[diamondversions]: https://arxiv.org/abs/1709.07343
[diamond1]: https://arxiv.org/pdf/1709.07343v1#page=52
[diamond]: https://arxiv.org/pdf/1709.07343v4
[lte]: https://xenaproject.wordpress.com/2020/12/05/liquid-tensor-experiment/
[ltehalf]: https://xenaproject.wordpress.com/2021/06/05/half-a-year-of-the-liquid-tensor-experiment-amazing-developments/
[ltedone]: https://leanprover-community.github.io/blog/posts/lte-final/
[lteexamples]: https://leanprover-community.github.io/blog/posts/lte-examples/
[cm]: https://people.mpim-bonn.mpg.de/scholze/Condensed.pdf
[clausen]: https://www.ihes.fr/en/interview-dustin-clausen/
[pyk]: https://webhomes.maths.ed.ac.uk/~cbarwick/papers/pyknotic.pdf#page=4
