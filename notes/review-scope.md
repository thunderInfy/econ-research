# Review scope as a choice

The Econ Office

Result 10 of [`market-theory.md`](market-theory.md) says that a licence needs no more hours than a merger. It rests on a rule: inside one firm each flagged exception is reviewed at $N^\beta$ sites, and under a licence it is reviewed at one. This note asks what is left when the scope of review is chosen. It is scoping work, not paper prose. The numerics are in [`analysis/market/scope.py`](../analysis/market/scope.py).

**Proved** means the proof is below. **Checked numerically** names what was computed. **Conjectured** means neither.

## Answers

1. **Replication.** An owner who can set scope, and who bears all hours and losses, never pays more than any licensing arrangement. The proof copies the arrangement and needs neither $\beta$ nor a power law (Result 1).
2. **Scope.** If $k$ reviews leave a flaw undiscovered with probability $k^{-\alpha}$, then with delivery time the owner's scope grows like $N^{b}$ with $b=1/(1+\alpha)$. So $\beta$ becomes an outcome. One shared library is worth extending without limit if $a>b$ and not if $a<b$, the paper's threshold with $b$ in place of $\beta$ (Results 2 to 5).
3. **When a licence wins.** Only when an assumption of Result 1 fails. We found one derived case that is not a commitment failure: producers who do not bear the whole loss. The others assume the advantage.
4. **Contracts.** If readings can be verified, assigned and paid for, licensees can reach the merger outcome. If one check serves all licensees, the checking-cost result shrinks to one check per library.
5. **Verdict.** Not a paper. At most one remark in the current one, plus a qualification of one published sentence (Section 7).

| our starting guess | outcome |
|---|---|
| Replication holds trivially | **Holds.** The assumptions that the owner bears everything and that ownership has no side effects do all the work. |
| If the author bears losses, licence and merger coincide | **Fails without a contract for review.** Licensees then have no reason to review for others. It holds if the author can buy readings at cost. |
| If sites bear their own losses, a licence saves hours but not total cost | **Half right.** It never saves total cost. It saves hours for a given library and site count, and can do so in small markets. In large markets it uses *more* hours, by an unbounded factor (Result 7). |
| No derived case for a licence without a commitment failure | **Fails.** Partial liability gives one (Result 8). It does break another assumption of Result 1. |

## 1. Replication

A *plan* lists everything physical: libraries, sites, loads, staff, and who reads which exception. An *arrangement* is a set of owners and contracts, and it leads to some plan. Its total cost is hours plus expected losses, wherever they fall. Fees are transfers.

Assumptions:

- (A1) Hours and losses depend on the plan and not on who owns the sites. In particular, input prices and effort do not change with ownership.
- (A2) One owner can choose any plan, including a different scope at each site, and have it carried out.
- (A3) The owner bears all hours and all losses.
- (A4) Common ownership adds no cost and no legal duty.

### Result 1. Replication (proved)

*Under (A1) to (A4) the least total cost under one owner is at most the total cost of any licensing arrangement. When the minimum is attained, it is strictly below the cost of every arrangement that does not reach an owner's optimum. One sufficient condition is that licensees spend hours checking software that an owner could skip without raising losses.*

*Proof.* Take the plan an arrangement leads to. By (A2) the owner can choose it, by (A1) it has the same hours and losses, by (A3) these are the owner's whole cost, and by (A4) nothing is added. Fees cancel. The owner's minimum is therefore no higher. If licensees check for $V>0$ hours without effect on losses, the owner copies the plan without them and saves $V$. ∎

**What is not used.** Power laws, $\beta$, equal loads, convexity, a single library and optimal behaviour by licensees.

**Commitment.** If nobody else acts strategically, (A2) needs no commitment. Hours and losses are the owner's at every date, so what remains of an optimal plan is still optimal later. The owner has no reason to interfere. Trouble starts when a manager or supplier responds to what the owner *might* do. Then the plan may no longer be carried out as written, which breaks (A2), or effort changes, which breaks (A1).

**Corollary (proved).** *If an owner may also run several libraries, one owner of all jobs is always among the cheapest ownerships.* The proof is the same. So every threshold below is about how many jobs share a *library*. None is about how many share an *owner*.

The argument is old. Grossman and Hart (1986, p. 693) give it for a firm that buys its supplier and keeps the old transfer price, and ask how integration can then ever be strictly worse. Williamson (1985, ch. 6) calls the policy selective intervention and argues that it is not feasible, because the acquired manager no longer looks after the assets and the owner controls the accounts. Both answers deny (A1) or (A2).

## 2. A model in which review is worth something

$B$ jobs share one library built in $z$ hours, with miss rate $H(z)\sim cz^{-a}$, positive, continuous and nonincreasing. There are $N$ sites with equal loads. As in the paper there are $2x$ exceptions, $x=BH(z)$, and a share $0<\epsilon<1$ is flagged. Each flagged exception is read at $k$ sites, $1\le k\le N$, including its own. Reviewing sites rotate uniformly, and every operator at a reviewing site spends half an hour.

- **Hours.** Let $y=(1-\epsilon+\epsilon k)x$ and $u=y/N<1$, the share of each operator's day spent reviewing. Hours are $z+\frac{N+\tau B+x}{1-u}$. Without delivery $\tau B$ they are $z+\frac{N+x+\tau Bu}{1-u}$.
- **Losses.** A flagged exception points to a possible flaw in the library. After $k$ readings the flaw remains undiscovered with probability $s(k)$, decreasing and convex, and then costs $\ell$ hours on each of the $B$ jobs. Expected losses are $2\epsilon\ell Bx\,s(k)$.

The leading case is $s(k)=k^{-\alpha}$, $\alpha>0$, and we write $b=1/(1+\alpha)$. We treat $k$ as real. If an owner instead mixes adjacent integers, $s$ is replaced by its linear interpolation, which lies between $s$ and a constant times $s$, so the growth orders below do not change. $E(B)$ is the owner's least cost net of $\tau B$, including losses.

### Result 2. Optimal scope (proved)

*Fix $z$ and $N$, let $n=\frac{N+x+\tau B}{N(1-u)}$ be operators per site, and let $s$ be differentiable. An interior $k$ is optimal if and only if*

$$2\ell B\,(-s'(k))=\frac{n}{1-u}.$$

*With $s=k^{-\alpha}$ this is $k^{1+\alpha}=2\alpha\ell B(1-u)/n$.*

*Proof.* Hours are increasing and strictly convex in $y$, with derivative $\frac{N+x+\tau B}{N(1-u)^2}=\frac n{1-u}$, and $dy/dk=\epsilon x$. Losses are convex in $k$ with derivative $2\epsilon\ell Bx\,s'(k)$. Equate the two and divide by $\epsilon x$. ∎

One more reading occupies all $n$ operators of a site. That is why scope depends on the size of a site.

### Result 3. Where a power law can come from (proved)

*Suppose each reading finds a given flaw with probability $p$, independently, and $p$ differs across flaws with distribution function $G$, $G(p)\sim gp^\alpha$ at $0$. Then $s(k)=\mathbb E(1-p)^k\sim g\,\Gamma(1+\alpha)k^{-\alpha}$. If $p$ has density $\alpha p^{\alpha-1}$ on $[0,1]$, then $s(k)=\frac{\Gamma(\alpha+1)\Gamma(k+1)}{\Gamma(k+\alpha+1)}$. If $p$ is one fixed number in $(0,1)$, then for given $z$ and $N$ the interior optimum is $k=\frac{1}{\lambda}\ln\frac{2\ell B\lambda(1-u)}{n}$ with $\lambda=-\ln(1-p)$.*

*Proof.* Integrate by parts: $s(k)=k\int_0^1(1-p)^{k-1}G(p)\,dp$. Substitute $p=t/k$. Since $(1-t/k)^{k-1}\le e\cdot e^{-t}$ and $G(p)\le g'p^\alpha$, dominated convergence gives $k^\alpha s(k)\to g\int_0^\infty t^\alpha e^{-t}dt$. The second claim is a Beta integral. The third puts $s=e^{-\lambda k}$ into Result 2. ∎

So uniform detectability gives $\alpha=1$ and $b=1/2$. If all flaws are equally hard to find, scope grows at most like $\ln B$ along any growing sequence of plans, which is $\beta=0$ for growth rates. **This does not explain a power law from nothing.** The exponent comes from how many flaws are nearly impossible to see. Brady, Anderson and Ball (1999) derive a failure rate of order $k/t$ after $t$ tests for software with many independent bugs. That is a related mechanism with exponent one, but it concerns a whole system and not one flaw, and it is not evidence about $\alpha$ here.

### Result 4. Growth of cost and scope, $a>b$ (proved)

*Let $s=k^{-\alpha}$ and $a>b$. Then $E(B)$ is of order $B^p$ with $p<1$, where*

| | $p$ | optimal scope $k$ |
|---|---|---|
| $\tau>0$ | $\frac{2}{2+a-b}$ | $\sim(2\alpha\ell N/\tau)^{b}$ |
| $\tau=0$, $a\le1+\alpha$ | $\frac{1+b}{1+a}$ | of order $B^{b}$ |
| $\tau=0$, $a>1+\alpha$ | $\frac{2}{1+a+\alpha}$ | $k=N$ once $B$ is large |

*For $\tau>0$, moreover, $E(B)\sim LB^p$ with $L=(2+a-b)\bigl[Ma^{-a}(1-b)^{-(1-b)}\bigr]^{1/(2+a-b)}$ and $M=c\,\epsilon\,\frac{1+\alpha}{\alpha}(2\alpha\ell)^b\tau^{1-b}$.*

*Proof.* Constants $K,c'>0$ may change from line to line.

*Delivery, lower bound.* Since $u\ge\epsilon kx/N$,

$$E\ge z+N+\epsilon Bx\Bigl(\frac{\tau k}{N}+2\ell k^{-\alpha}\Bigr)\ge z+N+\tfrac{M}{c}B^2H(z)N^{b-1}.\tag{1}$$

The second step minimizes over all $k>0$; the minimum is at $k=(2\alpha\ell N/\tau)^b$. Put $z=\zeta B^p$, $N=\nu B^p$. Because $2-ap-(1-b)p=p$, the right side divided by $B^p$ tends to $g(\zeta,\nu)=\zeta+\nu+M\zeta^{-a}\nu^{-(1-b)}$. The convergence is uniform on compact sets. Outside a large compact set in the positive quadrant the left side is large, since $H(z)\ge c'(1+z)^{-a}$. So $\liminf E/B^p\ge\min g$. The minimum has $\zeta=aW$, $\nu=(1-b)W$ with $W$ the last term of $g$, which gives $L$.

*Delivery, upper bound.* Use the minimizing $\zeta,\nu$, round $N$ up, and take the same $k$, which is below $N$ for large $B$. Then $x$ is of order $B^{1-ap}=o(B^p)$ because $p(1+a)>1$. Also $u$ is of order $xN^{b-1}$, that is $B^{p-1}\to0$, and $1-\epsilon$ is negligible next to $\epsilon k$. All terms of (1) are attained up to a factor tending to one.

*Delivery, scope.* At an optimum $E\le KB^p$. Hence $N/B\to0$, and $\tau Bu\le E$ gives $u\to0$. From $(1-\epsilon)x\le uN$ we get $x/B\to0$. So $n\sim\tau B/N$. Also $N\to\infty$: if $N$, and so $k$, stayed bounded along a sequence, losses would be at least $c'B^2H(z)$ and $E\ge c'B^{2/(1+a)}$, a larger order than $B^p$ because $b<1$. The ratio of marginal benefit to marginal cost in Result 2 is therefore asymptotic to $\frac{2\alpha\ell}{\tau}Nk^{-1-\alpha}$. It tends to infinity at $k=1$ and to zero at $k=N$, so the optimum is interior and the ratio is one.

*No delivery, lower bounds.* Since $N>y\ge\epsilon kx$,

$$E\ge z+c'BH(z)\,(k+Bk^{-\alpha})\ge z+c'B^{1+b}H(z),\qquad E\ge z+N+c'B^2H(z)N^{-\alpha},\tag{2}$$

the second because $k\le N$. Minimizing gives orders $B^{(1+b)/(1+a)}$ and $B^{2/(1+a+\alpha)}$. The first exponent is the larger one exactly when $a\le1+\alpha$.

*No delivery, upper bounds.* If $a\le1+\alpha$ take $z$ of order $B^p$, $k$ of order $B^b$ and $N$ a large multiple of $\max(y,k)$. Here $y$ is of order $B^{1+b-ap}=B^p$, and $b\le p$ because $ab\le1$. Then $u\le1/2$, $x$ is at most of order $y$, and all terms have order $B^p$. If $a>1+\alpha$ take $z$ and $N=k$ of order $B^p$. Then $x$ has order $B^{1-ap}\to0$, $u\to0$, and losses have order $B^{2-ap-\alpha p}=B^p$.

*No delivery, scope.* Let $a\le1+\alpha$ and $\varphi=k+Bk^{-\alpha}$. By (2) $E\ge c'(B\varphi)^{1/(1+a)}$ up to an additive constant, so $\varphi\le KB^b$ and $k$ has order $B^b$. Since $z\le KB^p$ and $N>\epsilon kx$, $N$ has order $B^p$. Let $a>1+\alpha$. Losses are at most $KB^p$ and $k\le N\le KB^p$, so $H\le KB^{p(1+\alpha)-2}$ and $z\ge c'B^p$. So $x\to0$ and, since $E\geq z+c'B^2z^{-a}k^{-\alpha}$ with $z\le KB^p$, also $k\ge c'B^p\to\infty$. Then $u\le kx/N+x/N\to0$ and $n\to1$. At any $k\le N$ the marginal benefit in Result 2 is at least $c'B\cdot B^{-p(1+\alpha)}$, which tends to infinity exactly because $a>1+\alpha$. The marginal cost tends to one. So $k=N$. ∎

*Checked numerically* between $B=10^{12}$ and $10^{16}$ for six $(a,\alpha,\tau)$: growth rates of cost and scope agree with the table within 0.003.

With delivery, the paper's formula $p=2/(2+a-\beta)$ reappears with $\beta=b$, now including losses, and scope is a power of the number of *sites*. Without delivery, scope follows the number of *jobs*. A rule $k=N^\beta$ then describes the optimum only through the exponent $\beta=\min\{1,(1+a)/(2+\alpha)\}$, which depends on the development technology too.

### Result 5. The threshold (proved)

*Let $s=k^{-\alpha}$.*

*(a) If $a<b$, that is $a(1+\alpha)<1$, cost per job with one library tends to infinity in $B$. In cheapest plans for large $Q$, no library serves more than a bounded number of jobs. This holds for any assignment of readers and any loads.*

*(b) If $a>b$, cost above delivery per job tends to zero with one library. In cheapest plans, libraries of any bounded size serve a vanishing share of $Q$, and the largest serves at least a fixed positive share. For $\tau>0$ its share tends to one.*

*Proof.* (a) Suppose cost is at most $mB$ along a sequence $B\to\infty$. Then $z\le mB$ and $N\le mB$, as each site needs one setup hour, and $H(z)\ge c'B^{-a}$. An operator has one day, so the shares $u_i$ of the day spent reading sum to less than $N$. If exceptions are flagged and read on average at $\bar k$ sites, that sum is $(1-\epsilon+\epsilon\bar k)x$. So $\bar k\le K/H\le KB^a$. By Jensen, losses per job are at least $2\epsilon\ell x\,\bar k^{-\alpha}\ge c'B^{1-a-a\alpha}\to\infty$, a contradiction. Cost per job is at most some $K$ for every library size in $[1,2]$. Any library large enough to cost more than $K$ per job could be split into libraries with sizes in $[1,2]$ at a saving, so a cheapest plan has none.

(b) Result 4 gives $E(Q)\le KQ^p$ for one library, so cheapest plans cost at most this. Each library costs at least one hour. Libraries of size at most $R$ number at least their jobs divided by $R$, so their share is at most $RKQ^{p-1}\to0$. Since $E(B)\ge\max(1,c'B^p)$ for suitable $c'$, sizes $q_i$ with shares $s_i$ satisfy $c'Q^p\sum s_i^p\le KQ^p$. As $\sum s_i^p\ge(\max s_i)^{p-1}$, the largest share is at least a positive constant. For $\tau>0$, libraries larger than $R$ cost at least $(L-\delta_R)q_i^p$ with $\delta_R\to0$, and together they have share $1-o(1)$. So $(L-\delta_R)\sum_{q_i>R}s_i^p\le L+o(1)$, and $\sum s_i^p\ge(\max s_i)^{p-1}(1-o(1))$ forces the largest share to one. ∎

**Sites that only review (proved).** The exponent $2/(2+a-b)$ uses uniform rotation and equal loads, where a reading occupies a whole production site. Suppose the owner may instead set up small sites that only review. Then $E(B)$ has order $B^r$ with

$$r=\max\Bigl\{\tfrac{2}{2+a},\ \tfrac{1+b}{1+a},\ \tfrac{2}{1+a+\alpha}\Bigr\}\quad(\tau>0).$$

*Proof.* Lower bounds: each site reads its own exceptions, so with $b_i$ jobs at site $i$ delivery there takes at least $\tau b_i(1+b_iH)$ hours, and the excess sums to at least $\tau B^2H/N$; with $z+N$ this gives the first. A reading takes at least half an hour, so hours are at least $\epsilon\bar kx$, and (2) gives the second by Jensen. The third is $\bar k\le N$. Upper bound: take $z$, the number of production sites and the number of review sites all of order $B^r$, with one operator per review site and enough review sites to keep their days at most half full, and $k$ of order $B^d$ with

$$\max\Bigl(0,\tfrac{2-(1+a)r}{\alpha}\Bigr)\le d\le\min\bigl(r,(1+a)r-1\bigr).$$

The three lower bounds on $r$ make this interval nonempty. Local review overhead, readings, and losses are then of order at most $B^r$, and $k$ is at most the number of review sites. ∎

Since $r<1$ exactly when $a>b$, the threshold stays. Part (a) covers such plans. Under (b), small libraries still have a vanishing share and the largest keeps a positive share, because the upper and lower bounds have the same order. We have not shown that its share tends to one. An upper bound alone would not give concentration. So the threshold is robust, and the formula $\beta=b$ for the cost exponent is not.

**How far to trust the model.** If some flaws can never be found by reading, for example because all sites use the same AI to review, then $s(k)\to s_\infty>0$. Losses are then at least $2\epsilon\ell s_\infty B^2H(z)$. The owner's cost has order at least $B^{2/(1+a)}$ whatever the scope, and the threshold becomes $a=1$ with no role for $\alpha$. (Proved: minimize $z+c'B^2H(z)$.)

## 3. Who is liable

A licence here has one site per licensee unless we say otherwise. A licensee decides only its own readings. Without a *review contract* nobody pays it to read for others. The library and the number of sites minimize the sellers' joint cost, which is what an author who can charge for quality and coordinate licensees would aim for. We do not derive this from a game. Except under *voluntary readings*, a licensee sees only its own exceptions.

### Result 6. Scope under three liability rules (proved)

*(a) Each site's owner bears the losses on its own jobs. One-site licensees who see only their own exceptions have $k=1$. A licensee with $m$ of the $N$ sites chooses $k^{1+\alpha}=2\alpha\ell\frac mNB(1-u)/n$ when this is between $1$ and $m$. At the same $u$ and $n$ that is $(m/N)^b$ times the owner's scope. Total cost is at least the owner's. With one-site licensees it is strictly higher if $k=1$ is not optimal for an owner.*

*(b) The author bears the losses. Without a review contract $k=1$, for licensees of any size. With verifiable readings that the author buys at cost, licence and merger have the same total cost. Under a merger the author is the owner.*

*(c) The customer bears the losses. If prices do not respond to them, $k=1$ and the same library is chosen under both, so hours and total cost are equal. If each seller's revenue falls by exactly the expected loss on its own jobs, the outcome is as in (a).*

*Proof.* (a) A one-site licensee has no other site to assign, and its own site already reads its exceptions. With $m$ sites, the licensee's loss from a flaw is $\ell\frac mNB$ in place of $\ell B$, and Result 2 applies. Total cost is at least the owner's by Result 1. (b) Extra readings cost a licensee hours and save it nothing. With a contract, the author's payment equals the hours, so the author faces the owner's problem. (c) Without a price response no producer gains from reading, and both minimize hours with $k=1$. With a full response the seller loses in revenue what the customer loses. ∎

*Voluntary readings (proved, $\tau>0$).* If licensees can see each other's flagged exceptions, one of them may read a neighbour's to protect its own customers, and $k=1$ is no longer right. With $q=B/N$ jobs and $n\ge\tau q$ operators, a reading after $j$ earlier ones gains at most $\alpha j^{-1-\alpha}\ell q$ and costs at least $\tau q/2$. So readings stop at

$$k\le1+(2\alpha\ell/\tau)^b$$

for any $N$. They can happen: with $N=2$, $B=200$, $H=10^{-4}$, $\tau=\epsilon=0.1$, $\ell=0.15$ and $\alpha=1$, a second reading saves the reader 7.5 hours of losses and costs about 5.6. But scope stays bounded while the owner's grows, which is free-riding, and for growth rates it is $\beta=0$. Without delivery there is no such bound, because a site with many jobs can still be small.

That liability does not matter when prices reflect it is a standard result, usually credited to Hamada (1976).

### Result 7. In large markets the licence also uses more hours (proved)

*Let $a>b$, and compare efficient plans under rule (a): the owner's, and the cheapest plan with $k=1$, where licensees see only their own exceptions. The ratio of licence hours above delivery to owner hours above delivery tends to infinity.*

*Proof.* The owner's hours are at most $E(B)\le KB^p$. Let $q=2/(1+a)$. Consider a library with $k=1$ and $B_i$ jobs, and first let $B_i\ge1$. With $z$ and $N$ suitable multiples of $B_i^q$, $x$ has order $B_i^{1-aq}\le B_i^q$, $u$ has order $1/B_i$, and losses have order $B_i^{2-aq}=B_i^q$. So the least cost net of delivery is at most $KB_i^q$. Losses at the optimum are no larger, so $H(z)\le KB_i^{q-2}$ and $z\ge c'B_i^{(2-q)/a}-K=c'B_i^q-K$. Hours are also at least one. So every library uses at least $c'\max(1,B_i^q)$ hours, which also holds for $B_i<1$. If $q\le1$, summing gives at least $c'B^q$. If $q>1$ it gives at least $c'B$. Finally $p<\min(q,1)$: with delivery $1+a<2+a-b$; without it $b<1$ and $\alpha>0$ give $p<q$. ∎

The owner substitutes review for development. The licensees cannot, so their library must be much better, and it costs more hours to build. This reverses the order in Result 10 of the market note, where losses are ignored. With delivery, voluntary readings are bounded and change only constants. Without delivery the result needs the assumption that licensees do not read each other's exceptions.

*Checked numerically*, $a=2$, $\alpha=1$, $\tau=0.05$, $\epsilon=0.1$, $\ell=0.01$, hours net of delivery:

| $B$ | owner's $k$ | hours: owner | hours: licence | total: owner | total: licence |
|---|---|---|---|---|---|
| $10^3$ | 1.5 | 47.8 | 47.3 | 49.4 | 49.7 |
| $10^4$ | 3.2 | 147.1 | 145.1 | 155.7 | 166.6 |
| $10^5$ | 6.1 | 481.6 | 503.5 | 522.2 | 637.1 |
| $10^6$ | 11.2 | 1640.0 | 1947.9 | 1818.2 | 2654.9 |

The parameters are illustrative, not estimates. At $10^3$ and $10^4$ jobs the licence does save a few hours. That depends on the parameters: with $\ell=0.1$ it uses more hours already at $10^3$.

## 4. When can a licence win on total cost?

By Result 1, only if (A1) to (A4) fail somewhere. The question is whether a failure *produces* the advantage or *is* the advantage.

### Result 8. Partial liability (proved by example)

*If producers bear only part of the losses, a licence can have strictly lower total cost than a merger.*

*Example.* One library, and licensees who see only their own exceptions. $B=1000$, $\tau=0.05$, $\epsilon=0.1$, $\ell=0.1$, $\alpha=1$. Producers bear a quarter of the losses. Development offers two libraries: 10 hours with miss rate $0.01$, or 120 hours with miss rate $0.0001$.

| | library | $k$ | hours net of delivery | losses | total |
|---|---|---|---|---|---|
| merger | 10 h | 3.2 | 103.8 | 62.2 | 166.1 |
| licence | 120 h | 1 | 124.8 | 2.0 | 126.8 |

The owner patches a poor library with review. Licensees cannot, so they pay for a good one, and customers gain. If producers bear all losses, the owner wins again. The values come from `scope.py`, which treats site counts and $k$ as real, and a test checks them. Codex recomputed the example with integers and found the same ranking (169.5 against 126.8). ∎

This is derived. It uses no commitment failure and no cost of ownership. It is a second-best effect: two distortions, too little borne and too little review, offset each other. It can go either way, and it does not apply at full liability. Courts that award more than the true loss would cause too much review in a merger for the same reason.

### The three proposed conditions

| condition | derived or assumed? |
|---|---|
| Owner cannot commit not to intervene | **Assumed**, unless someone's effort depends on it. An owner who bears everything does not want to intervene wrongly. |
| A duty of care attached to the legal entity | **Assumed.** It is the paper's rule renamed. |
| Owner cannot verify review effort | **No advantage for a licence from scope.** A licensee has even less reason to read for others. |

**Commitment.** Suppose a site manager's effort cannot be contracted on and is supplied only by someone who keeps the site's profit. Then (A1) fails. Count the savings below net of the cost of effort.

- *If effort saves $\Delta<1$ hours per site*, a licence with $k=1$ still costs at least $1-\Delta$ times its cost without effort. For $a>b$ that is of larger order than the owner's cost by the proof of Result 7, so the merger wins in large markets (proved).
- *If effort saves $0<\delta<\tau$ hours per job* and $a>1$, the licence saves $\delta B$ and its other costs have order $B^{2/(1+a)}$, so it wins in large markets (proved).

Either way the advantage comes from ownership of a residual claim, as in Grossman and Hart. Review scope has no part in it except as what the licence gives up.

**Duty of care.** Let the law require at least $N_f^\beta$ readings inside each legal entity with $N_f$ sites. A merger then costs more by assumption. Three things weaken it. An owner can keep sites in separate subsidiaries, if courts respect them. A duty set at the scope the owner would choose costs nothing. And a duty that follows the software binds the licence too. Only an excessive duty tied to common ownership helps the licence, and why the law would impose one needs its own model.

**Unverifiable effort.** Call a reading worthless if the reader has no stake. Under a merger the owner, and under a licence the contract, has to motivate readings at other sites. The reader under a licence gains only its own share of the avoided losses, and we assume that a manager in a merger can be given at least that. If not, we are back in the commitment case.

## 5. Contracts

### Result 9. What contracts restore (proved)

*(a) Suppose readings are verifiable, and the author or a joint body bears all losses, can assign readings and set staffing and site count by contract, and pays licensees their full extra hours. Then the licence attains the owner's least total cost.*

*(b) Suppose each licensee would otherwise check the library for $V(z)$ hours and an owner need not. If one certifier checks for all, the licence under (a) costs at most $V(z^*)$ more than the owner, with $z^*$ the owner's library, against $NV(z^*)$ for separate checks of the same plan. If $V(z)=vz^\theta$ with $\theta<1$ and the owner's $z^*\to\infty$, the extra cost is negligible relative to the owner's total. At $\theta=1$ the licence costs at most $1+v$ times as much. If the owner must make the same check, they tie.*

*(c) A warranty from the author, without payment for readings, moves losses to the author and leaves $k=1$.*

*Proof.* (a) The payer faces the owner's objective over the same plans, and payments cancel. (b) Copy the owner's plan and add one check. Since $z^*$ is part of the owner's cost, $V(z^*)\le vz^{*\theta-1}$ times that cost. (c) is Result 6(b). ∎

Part (a) asks a lot of the contract. An author who buys readings but leaves licensees to choose their size and staff need not reach the optimum. What matters for question 4 is that the gap, if any, comes from contracting.

Almost nothing of the checking-cost result remains once a check can be shared. It survives only if each licensee must check for itself: the check depends on local use, or the certifier is not trusted. The second moves the problem to the certifier. In both cases the ownership claim rests on information or trust and not on the technology of review.

## 6. What is established

| claim | status |
|---|---|
| Owner with free scope never does worse (1), with its corollary | proved; known argument |
| Scope rule, exponents, threshold (2 to 5) | proved for $s=k^{-\alpha}$ and, for exponents, uniform rotation |
| Exponent with review-only sites | proved; the argument for the upper bound is from the Codex review |
| Liability and contracts (6, 9) | proved; short |
| Licence uses more hours in large markets (7) | proved, and computed for one parameter set |
| Licence wins under partial liability (8) | one computed example |
| Any value of $\alpha$, $\ell$ or $v$ in practice | unknown; no data |

## 7. Verdict

**Not a paper. Drop "a licence beats a merger" as a claim about ownership.** Keep at most one remark for the current paper: a model of costly flaws makes the review exponent an outcome, $b=1/(1+\alpha)$, and the threshold $a=\beta$ becomes $a=1/(1+\alpha)$. The remark must state its conditions: delivery time, uniform rotation, equal loads and a power law for missed flaws. It says nothing at $a=b$.

**Why drop it.** With scope chosen and losses borne in full, the licence result disappears by a two-line argument from 1986. To bring it back, objectives, information, incentives or legal duties must differ between owner and licensees, and then that difference is the theory. Each proposed candidate is either assumed or belongs to the literature on incomplete contracts. The one derived exception, partial liability, is an example about second-best policy. We have no evidence on its size or even its usual sign.

**Why the remark may be worth it.** The commonest objection to Section 6 is likely to be that $\beta$ is imposed. The remark answers it in a paragraph and ties the exponent to something one could measure, how fast repeated reviews stop finding new flaws. It also tells the reader that the threshold concerns jobs per library.

**The strongest case against this verdict.** *That we should do more.* Results 4, 5 and 7 together are a small theory of quality control for shared software. A threshold that depends only on how fast development and how fast review remove flaws is clean, and Result 7 reverses a natural intuition: independent users of shared software save review hours and spend more in total, because development has to replace the review they do not do. That might carry a short paper about software review, without ownership in the title. We are not convinced because the power law goes in as a power law, the scope exponent depends on sites being indivisible review units, and a few flaws that no reviewer can see remove $\alpha$ from the threshold. Data on $s(k)$ would change our mind. *That we should do less.* The remark adds two parameters, $\alpha$ and $\ell$, to a paper that holds quality fixed by design. If space is short, the qualification below is enough.

### The published discussion

One sentence of `papers/ai-teams/discussion.tex` (lines 26 to 29) needs a qualification:

> They differ when teams in a firm review each other's exceptions, since with the teams unchanged a merger raises the average number of sites reviewing each flagged exception and a license does not.

It is correct under the paper's fixed rule. As written it reads as a property of mergers. An owner free to keep review local pays what the licensees pay. The paragraph goes on to say that the model does not address whether the additional review is worth its hours, which helps but does not make this point. A possible replacement:

> Under our fixed reporting rule, a merger raises the average number of sites reviewing each flagged exception and a license does not. An owner free to keep the separate reporting arrangements could match the license.

The same condition applies to the ownership shares in Section 6 when $a<\beta$. They assume that one firm has one library and one rule. An owner allowed several libraries with separate review could hold all jobs at the least cost (corollary to Result 1). The section states its rule, so this is a clarification and not an error. No other sentence on mergers or licences needs a change.

**What we would do next.** Make the one-sentence change. Decide on the remark only with the next revision. Do not start a licensing paper unless data on repeated review of the same exception turn up.

## Refutation attempt

We asked Codex (CLI 0.177.3, model `gpt-6.3-astra`, reasoning effort `medium`) to refute a complete draft of this note. The prompt was:

> Try to refute the main results in notes/review-scope.md. Read that note in full, then analysis/market/scope.py and papers/ai-teams/ownership.tex for the underlying model. You are a hostile referee in economic theory. For each of Results 1 to 9 and the corollary, look for a false statement, a missing assumption, a gap in the proof, or a counterexample; check the algebra and the exponents independently, and compute small examples where useful. Pay special attention to: Result 4 (all three rows, the constant L, and the scope claims), Result 5(a) and (b), Result 7 including a <= 1 and tau = 0, Result 6(a) and voluntary reading, the two commitment claims in Section 4, and whether the verdict and the proposed change to discussion.tex follow. Do not edit any file in the repository. Report, per result: holds / holds with a repair (give it) / false (give the counterexample). List real errors first, by severity, and say plainly if you find none.

It found no counterexample to the exponents, the constant $L$, the threshold or Result 7. It found these faults, all repaired above:

1. Result 6(a) ignored that a licensee may read a neighbour's exceptions, and our bound on such readings was off by the first reading. The example in Section 3 is Codex's.
2. We claimed that concentration needs only an upper bound on cost. It needs a matching lower bound. Codex also gave the construction that settles our conjecture about review-only sites. We checked it. With the lower bounds already in the draft it completes the proof.
3. Result 9(a) left out that the payer must control staffing and assignment, and Section 4 took a manager's stake for granted.
4. "A licence saves hours in small markets" depends on parameters.
5. The stated numerical tolerance was 0.002, and one case misses by 0.0022.
6. The proof of Result 4 did not rule out corner solutions, the logarithmic claim in Result 3 lacked a growing sequence, and "one must add a cost of ownership" was too strong.

It agreed that the unconditional ownership claim should go, and called the decision not to write a paper a matter of judgment. Its wording for the published sentence covers licensees with several teams, and we adopted it in substance. We did not run a second round on the repaired text.

## Sources

- Brady, R., R. Anderson and R. Ball (1999). *Murphy's law, the fitness of evolving species, and the limits of software reliability*. University of Cambridge Computer Laboratory, UCAM-CL-TR-471. Read: the sections that derive the $k/t$ law.
- Grossman, S. and O. Hart (1986). The costs and benefits of ownership: a theory of vertical and lateral integration. *Journal of Political Economy* 94(4), 691–719. Read: pages 691–694 only.
- Hamada, K. (1976). Liability rules and income distribution in product liability. *American Economic Review* 66(1), 228–234. Seen only in abstracts and search results.
- Williamson, O. (1985). *The Economic Institutions of Capitalism*, ch. 6. Read: a reprinted excerpt with omissions, not the full chapter.

Zhang (2026, SSRN 7086002), on who checks AI output and on liability, is covered in [`prior-work-auditing.md`](prior-work-auditing.md). Crémer (2010), a working paper on selective intervention, looks relevant; we saw only its record and do not rely on it. We have not searched systematically for earlier models of review scope under different liability rules, so none of this should be called new.
