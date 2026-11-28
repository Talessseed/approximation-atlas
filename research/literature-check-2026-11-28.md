# Literature check, 28 November 2026

Two arXiv searches covered submissions from 1 September through 28 November 2026. The first returned 43 records in cs.DC mentioning CONGEST or the LOCAL model in the abstract. The second returned 14 records in cs.DC or cs.DS with distributed or local and approximation, approximating, domination, dominating, matching, degeneracy, or covering in the title. The searches overlap. Proceedings and references supplied the older papers below.

| Source | Bounds checked |
| --- | --- |
| [Blin et al., arXiv v1](https://arxiv.org/html/2611.21511v1#Thmcorollary2) | Corollary 2 gives two unconditional lower bounds for estimating global degeneracy. The diameter, logarithmic factors, one-sided output convention, and Monte Carlo success probability come from Definition 1 and Theorem 3.3. |
| [Ji, Pai and Pemmaraju, arXiv v2](https://arxiv.org/html/2608.19096v2#Thmtheorem15) | Theorems 1, 3 and 15. The three sleeping tradeoffs use the revised domain of Theorem 15, including its upper bound on the tuning parameter. The paper uses the maximum closed-neighborhood size. |
| [Ghaffari and Portmann, SPAA 2022](https://arxiv.org/pdf/2305.06120#page=4) | Theorem 1.2 covers integral matching and vertex cover. Approximation holds in expectation, and both round bounds hold with high probability. Awake rounds are averaged over vertices for fixed accuracy. |
| [Kawarabayashi and Schwartzman, DISC 2018](https://doi.org/10.4230/LIPIcs.DISC.2018.35) | Theorems 9–12 and [full-version Theorem 18](https://arxiv.org/pdf/1711.10155v3#page=22) cover all five entries in Table 1. |
| [Chan, Sozio and Sun, IPDPS 2019](https://i.cs.hku.hk/~hubert/ipdps_2019.pdf) | Theorems I.1 and I.2 give a tradeoff for each round budget and a logarithmic-round specialization for each problem. Section II allows arbitrary nonnegative real weights in LOCAL and polynomially bounded nonnegative integer weights in CONGEST. |

The searches also returned previously indexed results on planar domination, sparse domination and covering with short broadcasts. The [bipartite densest-subgraph paper](https://arxiv.org/abs/2610.24114) measures probes to a graph. The [disjointness-compliable covering framework](https://arxiv.org/abs/2611.29237) gives polynomial-time algorithms. Neither states a LOCAL or CONGEST round bound for those guarantees.

One open follow-up is [Ghaffari and Yeoh, SPAA 2026](https://doi.org/10.1145/3816782.3819215). The publisher's full text was inaccessible during this check. Its matching, vertex cover and set cover bounds await verification from the primary text.
