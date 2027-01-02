# How fast do repeated reviews stop finding flaws?

The Econ Office, 2 January 2027. Companion to [review-scope.md](review-scope.md), Results 2, 3 and 5 and Section 7.
Code, data and tests are in [analysis/review/](../analysis/review/README.md).

Let s(k) be the probability that a flaw is still undiscovered after k reviews. If an owner chooses how many sites review a
flagged exception, the conclusion depends on the shape of s. With delivery time, in the large-scale limit of that note:

- (a) s(k) ~ k^-α: scope grows like N^(1/(1+α)), and the concentration threshold is a = 1/(1+α);
- (b) s(k) falls geometrically: scope grows at most like log N, so β = 0;
- (c) s(k) → s_inf > 0: the threshold is a = 1, whatever α is.

Every number below is marked **[R]** if we recomputed it from flaw-level data and **[S]** if we only repeat what the source
reports.

## Answers

1. **Usable public data exist, but they are few and mostly small.** The best are two sets of ten identical AI reviews whose
   lists of flaws were made without those reviews: 227 flaws and 66 flaws, CC BY 4.0. Most other repeated-review data, and
   the usability studies we looked at, list only the flaws that the reviews themselves found. Such lists cannot identify
   s_inf.
2. **The simplest version of (b) fits the data very poorly, and the data cannot separate (a), (b) and (c).** If
   flaws are independent, and reviews are independent given each flaw's detection probability, one common probability fits far worse than a distribution of probabilities, with or without some flaws that are never
   found. This compares likelihoods; we ran no formal test of it. After ten reviews 76% [69, 82] and 41%
   [28, 54] of flaws are still undiscovered [R]. But a plateau, a power law and a curve that turns geometric after the
   tenth review all fit the same counts. Their predictions for k = 100 range from .30 to .71 in the larger set [R].
3. **Repeating one model is worse than mixing reviewers, on average, but not clearly worse than repeating the best one.**
   If reviews are independent given the flaw, mixing cannot do worse than the *average* repeated reviewer; that is
   algebra. Against the *best* one, we find no clear gain.
4. **The data do not measure the paper's β.** They record one cheap model rereading a diff, not several sites with their
   own context and incentives reading one exception. They bear at most on the shape an owner would face if sites were
   interchangeable repeats.
5. **Verdict: (ii), one remark with numbers.** If the paper comes to need α, then (iv), with the design in Section 6. The
   data do not support an empirical section.

## 1. Datasets

"External" means the list of flaws was made without the reviews being counted. "Union" means a flaw is on the list because
one of those reviews found it, so s(n) = 0 by construction and **s_inf cannot be identified**.

| Data | Flaws | Reviews per flaw | Same or different reviewers | How the list was made | Licence | Bears on s_inf? |
|---|---|---|---|---|---|---|
| Haiku ten-pass, Validation Bench v0.1 | 227 in 168 PRs, 36 repositories | 10 | identical repeats of Haiku 5.5 | external labels, P0 and P1; PRs chosen for having one | data CC BY 4.0, code MIT | yes, as a bound |
| Haiku ten-pass, Martian offline set | 66 in 34 PRs | 10 | identical repeats of Haiku 5.5 | external labels, High and Critical | same | yes, as a bound |
| What gets past review, study 2 | 68 bugs, 35 projects | 10, plus repeats | 10 reviewers from 8 models; two models repeated | bugs fixed later, each proved by a test | MIT | yes, as a bound; 10 different reviewers |
| What gets past review, study 1 | 51 wrong patches | 11 | 11 different AI reviewers | tests | MIT | yes, as a bound; rejecting is not naming the flaw |
| cross-review-bench | 55 planted, 11 real with full data | 9 (3 × 3) | three agents, three repeats each | planted bugs; real bugs from later fixes | results CC BY 4.0, code MIT | yes, but tiny; its pooled bugs are union and excluded |
| harness-bench, firmware file | one file | 10 | identical repeats | union | data CC BY 4.0, code Apache-2.0 | **no** |
| Runeson and Wohlin (1998), code inspection | 109 in 5 programs | 4 or 5 | different people | defects known from development; 8 found by nobody | copyright; we commit counts only | weakly, n is too small |
| tokenomat.ai | 11 known bugs, 8 tasks | 191 reviews in all | repeats, and a second model | external | none seen; no raw data | aggregates only |
| depthfirst.com | 30 known vulnerabilities | up to 15 | repeats of a cheap model | external | none seen; no flaw-level data | aggregates only |
| Usability data in Vandewalle et al. (2020) | 30 to 145 problems per study | 15 to 76 participants | different people | union | not checked | **no** |

An external list is better than a union but is not neutral. Somebody found each flaw on it eventually, so it misses flaws
that nobody has ever found. It also measures what *this* kind of reviewer misses: Haiku saw the title, description and
diff, not the repository. Failures of the grader to recognise a correct finding raise s as well.

We found no flaw-level files for Briand et al. (2000), Petersson et al. (2004) or Nielsen and Landauer (1993), which we
know only from abstracts, snippets and other papers. We did not find a public archive of that literature's raw data; this
was a search of a few hours, not proof that none exists.

## 2. What ten identical reviews show

Observed s(k) averages over all subsets of k of the n reviews: a flaw found by x of n contributes C(n−x, k)/C(n, k).
Brackets are 95% intervals from 400 bootstrap draws of whole pull requests. All of this section is [R].
The likelihoods treat reviews as independent given the flaw, and flaws as independent of each other.

| | Validation Bench (227) | Martian (66) |
|---|---|---|
| flaws found by 0, 1, …, 10 reviews | 173, 16, 5, 7, 5, 3, 2, 3, 3, 3, 7 | 27, 6, 1, 6, 3, 0, 1, 5, 4, 5, 8 |
| s(1) | .896 [.860, .926] | .642 [.556, .728] |
| s(3) | .836 | .515 |
| s(5) | .805 | .467 |
| s(10) | .762 [.694, .819] | .409 [.280, .541] |
| slope −d log s/d log k, k = 1 to 3 | .063 [.044, .085] | .201 [.126, .320] |
| the same, k = 3 to 10 | .077 [.048, .111] | .191 [.102, .349] |
| gain slope, k = 2 to 8 (defined below) | .81 [.58, 1.10] | 1.08 [.67, 1.68] |

Log-likelihoods of the fits:

| | Validation Bench | Martian |
|---|---|---|
| one common p | −581.4 | −311.9 |
| common p, plus mass at p = 0 | −318.3 (p = .44, mass .76) | −187.9 |
| beta mixture | −239.4 (α = .07 [.05, .10]) | −131.4 (α = .21 [.12, .38]) |
| beta, plus mass at p = 0 | −239.4 (mass 0) | −131.2 (α = .38, mass .22) |
| nominal 95% profile range for the mass | 0 to .65 | 0 to .46 |
| the same for α, once a mass is allowed | .05 to .35 | .13 to 1.14 |
| unrestricted multinomial | −237.7 | −124.5 |

The profile ranges use the usual likelihood drop of 1.92 and ignore clustering by pull request. Bootstrapping pull requests
gives 0 to .63 and 0 to .47 for the mass, and .05 to .33 and .14 to 1.07 for α. α is the beta's first parameter, since the beta's s(k) ~ k^-α for large k. A strict rule for matching a finding to a flaw
changes little (α = .07 and .21; gain slopes .87 and .95).

**Very poor fit under the same independence assumptions (no formal test run):** all flaws are equally easy to find; also, all flaws that can be found are equally
easy to find. In the better-fitting beta and grid mixtures flaws differ a great deal, and many known flaws
were missed in all ten reviews.

**Not identified: the tail.** We refitted with free-form mixtures, which assume no formula. In each row the restriction
forces one of the three cases.

| Restriction on p | Case | Validation: log-lik.; s(20), s(100), s(1000) | Martian: log-lik.; s(20), s(100), s(1000) |
|---|---|---|---|
| beta | (a) | −239.4; .73, .65, .55 | −131.4; .35, .25, .15 |
| mass at 0, nothing in (0, .1) | (c) | −239.1; .73, .71, .71 | −129.5; .38, .36, .36 |
| every p ≥ .01 | (b) | −238.2; .68, .30, .00 | −128.7; .35, .12, .00 |
| every p ≥ .05 | (b) | −279.5 | −132.7; .18, .00, .00 |

The three cases fit about equally well at ten reviews and disagree completely at a thousand. These are examples of
distributions that fit, not predictions: others within the same restriction also fit. What can be rejected is a *high*
floor. If every p were at least .05, then of the flaws found at most twice, no more than 61% should have been found by
nobody. The shares are 173 of 194 and 27 of 34, with one-sided P-values of 6 × 10⁻¹⁹ and .016. We chose .05 after seeing
the data, so the second is only suggestive.

In the paper's examples with β = 3/4 there are 332 sites at 5,000 jobs and 18,341 at 500,000, so N^β is about 78 and 1,600
reviews. The data do not reach that range.

### Why no fitting method can fix this

Suppose that, given the flaw, reviews are independent with the same detection probability p. This is the model behind
s(k) = E(1−p)^k.

**Proved.** The chance of each tally depends on the distribution of p only through its first n moments. Move a mass w from
p = 0 to p = ε, where ε > 0. Each tally probability changes by at most w·nε, yet the limit of s falls by w. So F flaws,
drawn independently, cannot separate "never found" from "found with probability ε" when F·w·nε is well below 1.

It follows that:

- s(n) is an upper bound on s_inf, usually a loose one, since the earlier values of s restrict it further. The data do not
  supply a positive lower bound: any mass at 0 can be moved to a small enough ε without being noticed.
- No test can reliably reject "every p is at least some positive ε, with ε unknown". For any mixture there is one with that
  property that gives almost the same counts at n reviews. A test can reject a *given* ε, as above for .05.
- α describes p arbitrarily close to 0, so the same argument applies to it: the same counts are almost reproduced with a
  positive floor, which has no power-law tail. An estimate of α rests on an assumption about the shape of p near 0.

These are statements about telling distributions apart in finite samples. They do not say that every moment sequence is
compatible with every tail. If s(1) = .5 and s(2) = .25 exactly, for instance, then p = .5 for every flaw and s_inf = 0.

What an owner needs is therefore not the limit but s over the number of reviews that could actually be bought.

### The gain from one more review

Flaws that are never found drop out of s(k) − s(k+1), the gain from one more review. Define the *gain slope* as
−d log[s(k) − s(k+1)]/d log k. **Proved:** a mass at p = 0 leaves it unchanged, and if s(k) − s_inf ~ C·k^-α with α > 0, it
tends to 1 + α. So the gain slope and s_inf are separate things to estimate.

Over 2 to 8 reviews the gain slope is .81 [.58, 1.10] and 1.08 [.67, 1.68] [R]: each further review finds about 1/k as much
as the first ones did, roughly.

This does not translate directly into β. In Result 2 of review-scope.md the cost of another review also depends on N and k.
With B and z fixed, x = BH(z) (half the number of exceptions), a share ε flagged, utilization u (the share of the day spent
reviewing) and delivery hours τB, differentiating the
first-order condition gives

d log k / d log N = [(x+τB)/(N+x+τB) + 2u/(1−u)] / [g + 2εkx/(N(1−u))],

where g is the slope of −s'(k). It reduces to 1/g only when delivery dominates staffing, utilization is low and the optimum
is interior. Elsewhere it can be far off. With s = 2^-k, N = 10, k = 2, x = 1, ε = .5 and τB = 1 the elasticity is .32,
not .72. Even where 1/g is right, our range is reviews 2 to 8 of one cheap reviewer, and a local slope need not last. We
therefore draw no number for β from these slopes.

### The other sets

- **Code inspection by people** (109 defects) [R]: s(1) to s(4) = .68, .46, .30, .16 [.12, .21]. If every defect were
  equally hard and each inspector had their own miss rate, independence would give .68, .46, .31, .21. Eight defects were
  found by nobody, against 16 expected; if each inspector's finds fell at random, eight or fewer would have probability .002.
  So together the inspectors covered more than independence predicts. They may complement each other, or the list of known
  defects may have drawn on the inspections; we cannot tell which. Repeats of one model show the opposite pattern. Four
  reviews say nothing about the tail. Most of these defects are syntax errors.
- **Eleven different AI reviewers on 51 wrong patches** [R]: s(1) = .39, s(5) = .09, s(11) = .04 [0, .09]. The reviewers
  also reject good patches: the chance that a correct one escapes rejection falls from .76 to .41 over eleven reviews. A
  falling s is partly bought with false alarms.
- **Firmware** [R]: s(1) = .66, s(5) = .24, s(10) = 0, the zero being built in. Treating the ten-pass data the same way
  drives s(10) from .76 to 0 and s(1) from .90 to .56, which shows how much a union list misleads.
- **Aggregates** [S]: a cheap model found about 52%, 71% and 80% of 30 vulnerabilities in 1, 5 and 15 runs
  (depthfirst.com). That is a log-log slope of about .3 (our arithmetic), so still no visible geometric fall at 15. In
  tokenomat.ai's 11 bugs, one was found 0 times in 24 and another once in 24.

**Reported elsewhere.** Schaeffer et al. (2025; we read the abstract only) report that repeated attempts at one problem fail exponentially, and that
the average over problems follows a power law when enough problems have success rates near 0. Mathematically this is
Result 3 of review-scope.md.

## 3. Same model again, or a different reviewer?

Let q_A and q_B be the chances that reviewers A and B miss a given flaw, and let reviews be independent given the flaw.
Since (q_A² + q_B²)/2 ≥ q_A·q_B, one review from
each leaves, on average, no more flaws than two from the same one, averaged over A and B. That is algebra. The size of the
gain, and whether a mix beats the better of the two, are empirical. All [R]:

| | Same reviewer twice (or three times) | One of each | Gain over average | Gain over best |
|---|---|---|---|---|
| 68 merged bugs, 2 reviews | Opus 5.6 .603; Sonnet 5.6 .632 | .592 | .026 [0, .056] | .011 [−.022, .040] |
| 55 planted bugs, 3 reviews | Codex .055, Claude 0, Gemini .127 | 0 | .061 [.029, .098] | 0 |
| 11 real bugs, 3 reviews | .455, .273, .455 | .273 | .121 [0, .303] | 0 |

Asking Opus a different question the second time gave .574 on the merged bugs, a gain of .029 [0, .078] over asking the
same one twice.

Repeats of one model agree closely: in the planted set, nearly every bug was found by all three repeats or by none. More
variety helps with flaws that one model always misses, but 36 of the 68 merged bugs were missed by all ten reviews and 34
were still missed after the extra runs with another question [R; the 36 matches the source]. These are miss rates for
finite panels, not estimates of s_inf: a flaw that each of ten reviewers finds with probability .1 escapes them all 35% of
the time. For a fixed panel used again and again, s_inf is the share of flaws that *every* member finds with probability 0,
so mixing can lower it but need not remove it. People versus
models is not a fair comparison here, because the flaws differ.

## 4. The strongest case that this says nothing about β

1. **β is not an owner's choice in the paper.** It is imposed, and may reflect rules, liability or contracts. Then s(k) is
   irrelevant to it, however well measured.
2. **The reviewers are not sites.** Ten runs of one model share weights, prompt and input. Sites have their own context,
   data and reasons to care. They may share a tool, which pushes towards our repeats, or see different things, which
   pushes towards the human inspectors. The two cases look very different above, and we do not know which applies.
3. **The object is not a flagged exception.** These are raw diffs in separate projects. An exception has already been
   flagged, so it may point at the flaw, which raises p; or be flagged because it is hard, which lowers it.
4. **The selection is strong.** The flaws in the larger set are serious labels in PRs chosen for having one. The merged bugs
   are ones that survived review, so they are hard by construction. The true mix of easy and hard flaws fixes the shape of
   s, and no dataset samples it.
5. **The range is wrong.** n is 10; the paper's examples need about 70 to 1,600.
6. **The reviewer will change.** Haiku reading a diff leaves 76%. A better model with the repository would give another
   curve, and the sets already differ by nearly two to one.

We find points 1 and 5 decisive against calibrating β. What survives is narrower and only negative: in the two
sets of identical AI reviews, equally detectable flaws fit the counts very poorly under these independence
assumptions, and equal detectability is the simplest reason to expect β = 0.

## 5. Verdict

**(ii): one remark with numbers.** For example: "In two public sets of ten identical AI reviews, 76% and 41% of known
serious flaws were missed every time, and one common detection rate fits the counts very poorly if reviews are independent. Ten reviews
cannot show whether the missed flaws would ever be found, so the data do not choose between our cases." Any α quoted would be a product of the beta formula.

Not (i): the tail, which is the whole question, is unidentified. Not (iii): the poor fit of equal detectability is plain
and bears on a stated assumption. (iv) only if the paper makes chosen scope a main result.

**What would change it.** Towards (i): flaws listed in advance, at least 300 of them, each reviewed 40 or more times; or
field records of different sites reading the same exception, which would be worth far more. Towards (iii): a finding that
most of the never-found labels in the ten-pass data are wrong labels or grader misses, which would empty out the 76% and
the 41%.

## 6. If we ran our own (not run)

**How much is needed.** Flaws required for 80% power at the 5% level to detect a never-found mass, if the rest follow a
beta (second parameter .457 in the last row and 1 in the others) [R, a normal approximation; simulated power at
the tabulated size is .82, .85 and .83 in the three cases we tried, with errors of about .02]:

| α, mass | 10 reviews | 40 reviews | 100 reviews |
|---|---|---|---|
| .3, .1 | 17,604 | 3,824 | 1,858 |
| .3, .3 | 3,162 | 762 | 399 |
| .6, .3 | 436 | 111 | 62 |
| 1, .1 | 402 | 86 | 46 |
| 1, .3 | 120 | 35 | 22 |
| .38, .22 (the Martian fit) | 1,167 | 327 | 183 |

These numbers hold only if the beta is right and flaws are independent. By Section 2, no sample size helps without some
such assumption. The gain slope is a more modest target. With 300 independent flaws and 40 reviews its standard error
between k = 8 and 32 runs from .08 to .22 over the cases we tried: enough to tell 1 from 2, not 1.2 from 1.5. Halving it
takes four times as many flaws. Several flaws from one project, and correction for grading errors, would widen it.

**Design.**

- *Flaws:* 300, one per pull request, at most three per project, all fixed later and each proved by a test that fails
  before the fix. The list is frozen before any review is run.
- *Reviews:* 40 identical, independent reviews of each flaw, with access to the repository: 12,000 reviews. A second arm
  gives a random 100 of the same flaws 40 reviews spread evenly over four different models: 4,000 more. We have not priced
  this.
- *Grading:* blind to arm and to other grades; 200 pairs graded again by hand, and s corrected for the measured error. All
  never-found flaws are checked by hand for a wrong label.
- *Primary estimate:* the gain slope between k = 8 and 32, with a bootstrap over projects, reported as a fact about
  discovery. What it implies for scope needs the formula in Section 2 and values for its other terms, so no threshold for β
  is tested.
- *Secondary:* s(40), reported as an upper bound on s_inf and never as s_inf; the mass test, labelled as conditional on the
  beta; same model against mixed at k = 4.
- *Stopping:* fixed size. A pilot of 20 other flaws × 5 reviews measures only cost and grading error, and its data are
  discarded. Stop before the main run if the grader misses over 10% of true matches, or if the cost exceeds the approved
  budget. Otherwise run all 16,000 reviews, with no look at s(k) until the last is graded and no extension afterwards.

Before running it, the power of this exact design, with projects as clusters, should be simulated. Even this measures
repeated reviewers of known bugs. It would answer points 5 and 6 of Section 4 in part, and points 1 to 3
not at all.

## 7. Refutation attempt

We asked Codex (CLI 0.177.3, model gpt-6.3-astra, effort medium) to refute a draft of this note, with its own code and without
importing ours. It reproduced the tallies, all eight fits, the free-form fits, the reviewer comparisons, the sample sizes and
the standard errors of the 40-review gain slopes, and kept verdict (ii). It found these faults, which we checked and
repaired:

1. The draft said that scope responds to N with exponent 1/(gain slope). That holds only in a special regime. We solved its
   counterexample numerically and got the same .32. The claim is gone, and so is the design's test based on it.
2. The draft said the data allow any s_inf from 0 to s(n). Earlier values of s restrict it further.
3. Three other identification claims lacked assumptions: independence given the flaw, and the difference between exact
   identification and telling distributions apart in a finite sample.
4. A floor of .05 on p is doubtful in the Martian set too, not only in Validation Bench. We added the test.
5. The inspectors' eight complete misses are significantly fewer than independence predicts. We added the probability.
6. The mixing inequality needs independence, and misses by a finite panel are not permanent misses.
7. The design's precision was overstated: the standard error reaches .22 in a case we had left out. Power had been simulated
   only away from the tabulated sizes.
8. The ranges for α came from a coarse grid and were too narrow. They are now solved exactly.
9. Small errors: an upper figure of .76 that should have been .71, 270 sites where β = 3/4 gives 332, two roundings, and a
   claim about "wherever we can test it".

It could not check the sources, licences, grading, or whether the original reviews were really independent. We did not run a
second round, so the repaired text itself has not been checked independently. The prompt was:

> You are an independent referee. Try to refute the note notes/review-data.md in this repository. Its code is analysis/review/discovery.py, its data are analysis/review/detections.csv, tallies.csv and yields.csv, and its saved results are analysis/review/discovery.json. Background is in notes/review-scope.md, Results 2, 3 and 5. Do not change any file in the repository and do not use the network. Put scratch files in a new directory under /tmp whose name starts with e0267-codex. Keep each command under about a minute and use at most two processes.
>
> Write your own code; do not import discovery.py. Check at least:
> 1. From detections.csv, rebuild the two ten-review tallies (validation and martian, reviewer haiku, external list) and recompute s(k), the local slopes and the gain slope. Refit the four models (common p; common p with a mass at p=0; beta mixture; beta with a mass) by maximum likelihood and compare parameters and log likelihoods. Recompute the profile ranges for the mass.
> 2. The free-form fits: a mass at 0 with nothing in (0,.1); every p at least .01; every p at least .05. Are the log likelihoods right, and is the conclusion that the three tails cannot be separated justified? Note that s(k) at large k may not be unique within a restriction.
> 3. The identification claims in the section "Why no fitting method can fix this". Is each one true as stated? Give counterexamples.
> 4. The gain-slope claim: is it right that a mass at p=0 drops out, that the limit is 1+alpha, and that chosen scope responds locally with exponent 1/(gain slope)? Under what conditions does this fail?
> 5. The comparison of same and mixed reviewers: the inequality, and the numbers for the merged and cross-planted/cross-real data.
> 6. The human-inspection independence benchmark.
> 7. The design table: flaws needed for 80% power, including whether the boundary test and normal approximation are handled properly, and the standard errors of the gain slope with 300 flaws.
> 8. Whether the verdict, the strongest-case section and the design follow from the evidence. Is anything overstated, or any number in the note inconsistent with discovery.json?
>
> Report only faults you can support, most serious first, each with the exact sentence or number, why it is wrong, and a correction. Then list what you checked and found correct. Say what you could not check.

## 8. Sources

Fetched 2 January 2027. Exact commits, file hashes and download commands are in
[analysis/review/](../analysis/review/README.md).

**Flaw-level data, used; documentation for the parts used read in full**

- Sharma, haiku-ten-pass follow-up, github.com/tuhinkanti/papers at 7cce3ee, `cost-of-a-bug/followups/haiku-ten-pass/`.
  The parent paper (arXiv:2612.25690) and its other studies were read in part. They have a cap of two comments per review
  and mostly two repeats per setting, so we did not use them.
- github.com/MohammadHijjawi97/what-gets-past-review at 5e934f6. Study 1 reuses data from trustmybot/research-artifacts
  (arXiv:2611.33639), whose README we read in part.
- github.com/lploc94/cross-review-bench at 4f3def6, and cross-review.tlelabs.com/benchmark.
- github.com/Ecro/harness-bench at aac47f8 (its FINDINGS.md), and edgelog.dev/blog/how-many-ai-code-reviews, first part.
- Runeson and Wohlin (1998), "An experimental evaluation of an experience-based capture-recapture method in software code
  inspections", wohlin.eu/esem98.pdf: the experiment and its data tables.

**Read in full; aggregates only**

- tokenomat.ai/blog/second-model-code-review-rounds (10 December 2026).
- depthfirst.com/research/bon-vulnerability-discovery, Potham and Michi (2 November 2026).

**Read in part**

- Vandewalle et al. (2020), BMC Medical Research Methodology, PMC7653970: usability; the text we got was cut short.

**Abstract or search snippet only; leads, not evidence**

- Schaeffer et al. (2025), ICML, arXiv:2502.17578, which builds on Brown et al., arXiv:2407.21787.
- Snyk VulnBench JS 1.0, arXiv:2606.15762: five repeats. CRBugBench, arXiv:2610.13668.
- Briand et al. (2000); Petersson et al. (2004); Nielsen and Molich (1990); Nielsen and Landauer (1993); Hertzum and
  Jacobsen; Schmettow et al. (2013).
