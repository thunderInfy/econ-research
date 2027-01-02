# Why prices can overstate how many jobs a team can finish

The Econ Office

Five workers took six skill tests. On each test one worker scored 9 and the other four scored 1. The analyst has six separate lists of scores. Did the same worker come first every time? The manager knows who can do what, but the analyst has lost the links across lists.

Suppose a score is an hourly production rate. As in the [assignment note](q1-competence.md), each worker has one hour to divide freely among tasks, and contributions to a task add up. Here a job requires one unit of every task. Jobs are divisible, so the team finishes as many jobs as its smallest task total.

How many jobs could the team finish under the most favorable reading of the lists? At every set of nonnegative task prices, some compatible team can produce work worth 7.5 jobs or more. Even the best team consistent with the lists can finish only about 5.32.

## What passes every price test?

Let the numbers of workers $N$ and tasks $m$ be positive integers. A compatible roster assigns each list's $N$ positive finite rates to the workers, one apiece. Tied entries have distinct labels.

At prices $p\ge0$, multiply each score by its task's price. **Maximum revenue over compatible rosters** is $H(p)$, the sum of the $N$ largest priced scores. Prices value output without assuming trade.

The team has $N$ hours, at most one per entry. To attain $H(p)$ we assign the selected entries to different workers, complete each list and have each worker spend the hour on the selected task. The maximizing roster can change with prices.

Normalize nonzero $p\ge0$ to sum to one. Each job then uses inputs worth one, so $H(p)$ bounds the number of jobs. At equal prices $H(p)=5(9/6)=7.5$.

To see why no prices give a tighter bound, consider six plans. In each we leave out a different task, give the other five 9s to different workers and have each work full time at that rate. Any worker can hold the unused 9.

Each task gets nine units in five plans and zero in one, averaging 7.5 units. At any prices at least one plan earns as much as this average bundle. Pooling equal shares of the six outputs suffices for 7.5 jobs. A lottery over the plans finishes zero jobs in every draw.

## What one team can do

Fix any roster first. With six tasks and five workers, at least two tasks share a fastest worker. Price that pair at 9 each and the other four at 1 each. The shared leader earns at most 81. Each other worker earns at most 9, even when splitting time. Hence $Y$ jobs require

$$
22Y\le 81+4\cdot9=117.
$$

Why didn't these prices rule out 7.5 jobs? Given the prices first, we could assign the two expensive tasks to different leaders and earn $H(p)=2\cdot81+3\cdot9=189$, more than the $22\cdot7.5=165$ required.

One team attains $117/22$ jobs. One worker leads two tasks and spends half an hour on each. Each of the other four leads a different remaining task, spends $13/22$ of an hour on it and gives $9/44$ to each of the paired tasks. All six tasks receive the same output since

$$
9\cdot\frac{13}{22}=\frac92+4\cdot\frac9{44}=\frac{117}{22}.
$$

Across the six plans each task gets five hours at rate 9, an average of $5/6$ of an hour. Matching that average on the pair would take $5/3$ hours from one worker. After the half-hour split, each paired task falls short by $7.5-9/2=3$ units. Closing both gaps at rate 1 would take six hours. The other four workers have only four hours and add just $9/11$ units per paired task in this schedule.

If one worker holds all six 9s, the team produces at most $9+4=13$ units in total. Dividing every hour equally across tasks attains $13/6$ jobs. The analyst sees the same lists in both cases.

## What the prices identify

Let $U$ be the set of nonnegative task bundles feasible on at least one compatible roster. Let $W$ be the corresponding set for a divisible population of mass $N$. A skill profile picks one labeled entry from each list. Profile masses are nonnegative and sum to one across profiles containing any given entry. Each profile supplies its mass in hours. Both models allow idle time and free disposal of output.

Which bundles pass every price test? We have

$$
W=\operatorname{conv}(U)=\{z\ge0: p\cdot z\le H(p)\ \text{for all }p\ge0\}.
$$

Mixing rosters and their hours in any proportions preserves the required masses, so $W$ contains the convex hull of $U$. With at most one hour per entry and $N$ hours overall, every population plan respects the global bound $H(p)$.

Conversely, $U$ is a finite union of compact sets, one per roster with closed, bounded time and disposal constraints. Its convex hull is compact. At signed prices $q$, maximum revenue on the hull is $H(q_+)$, where $q_+$ replaces negative prices by zero. Averaging cannot raise the maximum, and we can attain it by discarding negatively priced outputs. Every $z\ge0$ passing the tests satisfies

$$
q\cdot z\le q_+\cdot z\le H(q_+).
$$

If $z$ were outside the hull, some $q$ would strictly separate it from the hull, contradicting this inequality.

Let $B$ and $R$ be the maximum numbers of jobs in $U$ and $W$, respectively. At normalized prices, $Y$ units of every task are worth $Y$, so

$$
R=\min_{p\ge0,\ \sum_{j=1}^m p_j=1}H(p).
$$

Dividing profile masses by $N$ gives a joint distribution with marginal probability $1/N$ for each labeled entry. At $p\ge0$ a worker can choose the single task with the highest priced score. Maximizing the expectation of that score over distributions with these marginals is a special case of [Doan and Natarajan (2011 revision), §2, Theorem 1](https://optimization-online.org/wp-content/uploads/2010/10/2752.pdf#page=6). Sampling a worker uniformly from a roster earning $H(p)$ attains the maximum of $H(p)/N$ per hour.

The convex hull identity concerns outputs. Even with uniform marginals, some profile distributions cannot arise by mixing rosters and sampling a worker uniformly from the chosen roster, as [Friesecke, Example 1.1](https://arxiv.org/pdf/1808.04318#page=5) shows.

## How much can one roster deliver?

Fix $0<b<1$. Suppose each rate is at least $b$ times the highest rate on its own list. Define

$$
C(x)=\frac{(1+x)[b+(1-b)x]}{b+(2-b)x},
\qquad c_N=\min_{h=0,\ldots,N} C(h/N).
$$

Then $c_N W\subseteq U$. For each target in $W$ some roster can deliver at least the fraction $c_N$ of every component simultaneously. The roster may depend on the target. Taking $R$ units of every task gives $B\ge c_N R$. With one worker there is only one profile, so $U=W$, $B=R$ and $c_1=1$.

**Assigning the hours.** Take a population plan for the target and assign any idle time arbitrarily. For each task keep its total hours but draw them from its fastest entries first, up to one hour per entry. The same cap held in the original plan, so output cannot fall. We now have whole hours and at most one fractional piece per task, each tied to a specific entry.

Starting with one load per positive piece, we repeatedly merge the two smallest loads until $N$ remain. This grouping argument for probability masses appears in [Cicalese, Gargano and Vaccaro, proof of Lemma 3](https://arxiv.org/pdf/1704.07059#page=3) and [Sason, proof of Theorem 2, (43)](https://arxiv.org/pdf/1812.03324#page=11). At every stage all loads sum to $N$. While more than $N$ remain, at least two are below one. Whole hours therefore stay alone. Each worker can take one provisional load without getting two entries from the same task. We fill the unused positions in each list arbitrarily.

The largest load is at most twice the smallest. Unless all equal one, the largest exceeds one and came from a merge. At that merge every other load was at least half the merged sum, and subsequent merges only increase loads.

**Covering excess hours.** Multiply every piece by $c=c_N$. Suppose $h$ workers now exceed one hour, with combined load $T$ before scaling. Comparing each of their original loads with each remaining load gives

$$
(N-h)T\le 2h(N-T),\qquad
D=cT-h\le \frac{2chN}{N+h}-h,
$$

where $D$ is the total time we trim to bring each overloaded worker down to one hour. The other workers have $N(1-c)+D$ hours free. By the rate floor, they can replace the output of each trimmed hour in at most $1/b$ hours on the same task, splitting the work as needed. Thus $D/b\le N(1-c)+D$ suffices, or equivalently

$$
(1-b)D\le bN(1-c).
$$

Substituting the upper bound for $D$ gives exactly the sufficient condition $c\le C(h/N)$, true by construction.

**Sharpness.** For each $N$ and $b$ the guarantee is sharp when task counts and admissible lists can vary. For $N\ge2$ take a minimizing $h$. It lies strictly between zero and $N$ since $C$ equals one at both endpoints and is smaller inside. Give each of $N+h$ tasks one rate of 1 and all others $b$. Total output cannot exceed $N$. Mixing equally over all choices of $N$ tasks staffed full time by distinct leaders gives each task $R=N/(N+h)$ units, attaining the bound.

Rank workers by the number of tasks they lead on any given roster. The top $h$ lead at least $2h$ between them. Otherwise the last of the top $h$ leads at most one, so each remaining worker leads at most one. That accounts for at most $(2h-1)+(N-h)<N+h$ tasks. Price $2h$ tasks led by the top $h$ workers at 1 and the others at $b$. Only the top $h$ can earn more than $b$ each, and nobody earns more than 1. Hence

$$
B\le\frac{h+b(N-h)}{2h+b(N-h)}=c_N R.
$$

The guarantee gives equality. With five workers and $b=1/9$, the minimum occurs at $h=1$. The six lists we started with attain $B/R=39/55$, even though the team with all six 9s on one worker reaches only $13/45$ of the price bound.
