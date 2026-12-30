# Theory: Types of Overround

## Definitions

We have an event, with $n$ mutually exclusive outcomes, indexed by $i = 1, 2, \ldots, n$.

| <div style="width:100px">Symbol</div> | Meaning |
| --- | --- |
| $p_i$ | The true probability of outcome $i$ occurring. since mutually exclusive, $\displaystyle\sum_{i=1}^{n} p_i = 1$. Also, $p_i > 0$ for all $i$. |
| $o_i = \frac{1}{p_i}$ | The fair, decimal odds for outcome i. These will be modified in all kinds of ways in the different methods, to become $o_i'$. |
| $s_i$ | The total stake from all bettors, the BM receives on outcome $i$. |
| $o_i' = \frac{1}{p_i'}$ | The modified odds for outcome $i$, which may be different from the fair odds $o_i$, with their own implied probabilities $p_i' = 1 / o_i'$. |
| $B = \displaystyle\sum_{i=1}^{n} p_i'$ | The Booksum. |
| $B - 1$ | The overround. |

| <div style="width:100px">Abbreviations</div> | Meaning |
| --- | --- |
| BM | Bookmaker |

We will look at mainly these 2 expected values, each in the two variants "on outcome $i$" and "summed over the whole event".

| <div style="width:100px">Expected value</div> | on outcome $i$ | summed over the event |
| --- | --- | --- |
| $\mathbb{E}[\text{payout}]$ | $p_i \, s_i \, o_i'$ | $\displaystyle\sum_{i=1}^{n} p_i \, s_i \, o_i'$ |
| $\mathbb{E}[\text{profit for the BM}]$ |  $s_i - s_i \, p_i \, o_i' =$ $s_i \left( 1 - p_i \, o_i' \right)$ | $\displaystyle\sum_{i=1}^{n} s_i - s_i \, p_i \, o_i' =$ $\displaystyle\sum_{i=1}^{n} s_i \left( 1 - p_i \, o_i' \right)$ |


## Methods

### (0) Fair Odds

$$
p_i' = p_i \qquad \text{and} \qquad o_i' = o_i
$$


- => $o_i' = o_i = \dfrac{1}{p_i}$
- => $B = \displaystyle\sum_{i=1}^{n} p_i' = \displaystyle\sum_{i=1}^{n} p_i = 1$, so $B - 1 = 0$ => no overround.


$$
\begin{aligned}
\mathbb{E}[\text{payout on outcome } i] &= p_i \, s_i \, o_i' = s_i \\
\mathbb{E}[\text{profit BM on outcome } i] &= s_i \left( 1 - p_i \, o_i' \right) = 0 \\

&\implies \text{expected payout always eq. to stake} \\
&\implies \text{expected BM profit always } 0

\\

\end{aligned}
$$


### (1) Multiplicative Method

This transformation is discussed by Clarke et al. (2017) [[2]](#ref-clarke2017).

$$
p_i' = B \cdot p_i \qquad \text{with} \qquad 1 < B < \frac{1}{\max_i p_i}
$$

Every quoted probability is the true one, scaled by one common factor, which is actually the Booksum itself.

- => $\displaystyle\sum_{i=1}^{n} p_i' = \displaystyle\sum_{i=1}^{n} B \, p_i = B$.
- => $o_{i, mult}' = \dfrac{o_i}{B} = \dfrac{1}{B \, p_i}$



$$
\begin{aligned}
\mathbb{E}[\text{payout on outcome } i] &= p_i \, s_i \, o_i' = \frac{s_i}{B} \\

&\implies \text{expected payout always smaller than stake }
\\

\mathbb{E}[\text{profit BM on outcome } i] &= s_i \left( 1 - \frac{1}{B} \right) \\
\mathbb{E}[\text{profit BM on event}] &= \sum_{i=1}^{n} s_i \left( 1 - \frac{1}{B} \right) = \frac{B - 1}{B} \sum_{i=1}^{n} s_i \\

&\implies \text{expected BM profit always > 0 }
\end{aligned}
$$


### (2) Additive Method

This transformation is discussed by Clarke et al. (2017) [[2]](#ref-clarke2017).

$$
p_i' = p_i + m \qquad \text{with} \qquad 0 < m < 1 - \max_i p_i
$$


- => $o_{i, add}' = \dfrac{1}{p_i + m}$
- => $B = \sum_{i=1}^{n} (p_i + m) = 1 + n \, m$
- => $B - 1 = n \, m$


$$
\begin{aligned}
\mathbb{E}[\text{payout on event}] &= \sum_{i=1}^{n} p_i s_i o_i' = \sum_{i=1}^{n} \frac{p_i \, s_i}{p_i + m} = \sum_{i=1}^{n} \underbrace{\frac{s_i}{1 + \frac{m}{p_i}}}_{< \, s_i} \\

&\implies \text{expected payout always smaller than stake }
\\

\mathbb{E}[\text{profit BM on event}] &= \sum_{i=1}^{n} s_i - \mathbb{E}[\text{payout on event}] = \sum_{i=1}^{n} s_i \left( 1 - \frac{p_i}{p_i + m} \right) = \sum_{i=1}^{n} s_i \, \frac{m}{p_i + m} \\

&\implies \text{expected BM profit always > 0 }
\end{aligned}
$$


### (3) Power Method

The power method is detailed in Clarke (2016) [[1]](#ref-clarke2016) and compared against the other adjustment methods in Clarke et al. (2017) [[2]](#ref-clarke2017).

$$
p_i' = p_i^k \qquad \text{with} \qquad 0 < k < 1
$$

- => $o_{i, exp}' = o_i^k = \dfrac{1}{p_i^k}$
- => $B = \displaystyle\sum_{i=1}^{n} p_i^k$ (For a target booksum $B$, $k$ is defined implicitly by the equation, and has to be solved numerically (e.g. bisection or Newton))

- => $B - 1 = \displaystyle\sum_{i=1}^{n} p_i^k - 1$


$$
\begin{aligned}
\mathbb{E}[\text{payout on event}] &= \sum_{i=1}^{n} p_i s_i o_i' = \sum_{i=1}^{n} s_i \, p_i^{1-k} \\


&\implies \text{expected payout always smaller than stake }

\\

\mathbb{E}[\text{profit BM on event}] &=  \sum_{i=1}^{n} s_i \left( 1 - p_i^{1-k} \right) \\

&\implies \text{expected BM profit always > 0 }
\end{aligned}
$$

## Insiders

To talk about insiders, we first need to define how much money sits where. Firstly, we define the total amount of money in the market as  exactly $1$. We define the proportion of money from insiders as $z$, and the proportion of money from outsiders as $1 - z$.

> Note: The insider-outsider idea comes from Shin (1991) [[3]](#ref-shin1991) and Shin (1992) [[4]](#ref-shin1992). His model is more general than what I need here, so I use a simplified version: z stays constant, and outsiders bet according to the true probabilities. That keeps the algebra nice and simple.

Insiders will always bet on the winning outcome, so we dont have to look at how they distribute their money across the outcomes.

Since previously we treated all bettors as outsiders, we now just say that the stakes $s_i$ are distributed from the $1-z$ proportion of money on outsiders.

So basically, two knobs we need to look at: **(a)** How is money split between insiders and outsiders, and **(b)** among outsiders, how is it split across the outcomes.

<img src="assets/proportions.svg" alt="Proportions of insiders and outsiders" width="500" style="margin-bottom: 10px;"/>

Well assume, the outsiders distribute their money according to the true probabilities $p_i$. So, the the stakes $s_i$ are equal to the true probabilities $p_i$ multiplied by the proportion of money on outsiders, $1 - z$.

The stake on outcome $i$, when it wins, is then:
$$
\underbrace{z}_{\substack{\text{the insiders' money, all of it} \\ \text{on the winning outcome: here } i}}
+
\underbrace{(1 - z) p_i}_{\substack{\text{the outsiders' money} \\ \text{on outcome } i \text{, spread by } p_i}}
$$

Well quickly define $a_i$ as the expected amount of winning money on outcome $i$:
$$
a_i = p_i \left( z + (1 - z) p_i \right)
$$

For now its not important to intuitivly understand $a_i$, but well use it for simplification in following formulae.

Since later we want to make modiofications or calculations with regards to the profit the bookmaker makes, lets quickly note down:

$$
\mathbb{E}[\text{profit for BM on}] = \mathbb{E}[\text{stake on}] - \mathbb{E}[\text{payout on}] \qquad \text{(outcome i)}
$$

So we need to work out those two components.

$$
\begin{aligned}
\colorbox{#d98773}{$\textcolor{black}{\mathbb{E}[\text{stake on outcome i}]}$}
    &= p_i \cdot \underbrace{((1 - z) p_i + z)}_{\substack{\text{the stake on outcome } i, \\ \text{when it wins}}} +
    (1 - p_i) \cdot \underbrace{(1 - z)p_i}_{\substack{\text{the stake on outcome } i, \\ \text{when it loses}}} \\
    
    &= p_i \left( (1 - z) p_i + z \right) + (1 - p_i) (1 - z)p_i \\
    &= (1 - z) p_i^2 + z p_i + (1 - p_i) (1 - z) p_i \\
    &= (1 - z) p_i^2 + z p_i + (1 - z) p_i - (1 - z) p_i^2 \\
    &= z p_i + (1 - z) p_i \\
    &= \colorbox{#d98773}{$\textcolor{black}{p_i}$}
\end{aligned}
$$

$$
\begin{aligned}
\colorbox{#d98773}{$\textcolor{black}{\mathbb{E}[\text{payout for stake on outcome i}]}$}
    &= p_i \cdot o_i' \cdot ((1 - z) p_i + z) + (1 - p_i) \cdot 0 \\
    &= o_i' \cdot \left( z p_i + (1 - z) p_i^2 \right) \\
    &= \colorbox{#d98773}{$\textcolor{black}{o_i' a_i}$}
\end{aligned}
$$

Summing over all outcomes for an event we get:

$$
\mathbb{E}[\text{payout for event}] = \sum_{i=1}^{n} o_i' a_i
$$ 

## Covering against Insiders
### (1) Direct approach: Cover for insiders exactly on each outcome

Say we want to directly cover the expected loss to insiders on each outcome.

We would simply set $\mathbb{E}[\text{profit for BM on outcome i}] = 0$ for each outcome $i$, and solve for $p_i'$:

$$
\begin{aligned}
\mathbb{E}[\text{profit for BM on outcome i}]
    &= \mathbb{E}[\text{stake on outcome i}] - \mathbb{E}[\text{payout for stake on outcome i}] = 0 \\
    &= p_i - o_i' a_i = 0 \\
    &\iff o_i' a_i = p_i \\
    &\iff o_i' = \frac{p_i}{a_i} = \frac{p_i}{p_i \left( z + (1 - z) p_i \right)} = \frac{1}{z + (1 - z) p_i}
\end{aligned}
$$

This leaves us with the odds, and we can also calculate the Booksum by summing the implied probabilities:

$$
B = \sum_{i=1}^{n} p_i' = \sum_{i=1}^{n} \frac{1}{o_i'} = \sum_{i=1}^{n} \left( z + (1 - z) p_i \right) = n z + (1 - z) \underbrace{\sum_{i=1}^{n} p_i}_{= 1} = 1 + (n - 1) z
$$

The final formulas, super simple:

$$
\fcolorbox{#d98773}{transparent}{$
\begin{aligned}
    p_i' &= z + (1 - z) p_i \\
    B &= 1 + (n - 1) z
\end{aligned}$}
$$

### (2) In Shin's model: Cover for insiders exactly across all outcomes simultaneously

Previously, we covered each outcome seperatly. This is not optimal. 

So now, lets set the expected profit per game to 0, instead of just each outcome.

$$
\begin{aligned}
\mathbb{E}[\text{profit for BM on event}] &= \sum_{i=1}^{n} \mathbb{E}[\text{profit for BM on outcome i}] \\
    &= \mathbb{E}[\text{stake on event}] - \mathbb{E}[\text{payout for stake on event}] \\

    &= \sum_{i=1}^{n} p_i - \sum_{i=1}^{n} o_i' a_i = 0 \\

    &\iff \fcolorbox{#d98773}{transparent}{$
        1 = \sum_{i=1}^{n} o_i' a_i
    $}
\end{aligned}
$$

This gives us one condition, but it isnt enough to determine B.

In the previous section, we had a formula for each outcome odds, where only z was left undetermined, so n independent equations, each with **one unknown**.
Remember $a_i = p_i \left( z + (1 - z) p_i \right)$, so now we have one equation, with the **n unknowns** $o_i'$ in it. Infinitly many sets of odds could satisfy this equation. As we previously learned, this is the headroom we can use, to optimize to the lowest B.

So, we want to minimize the Booksum $B = \sum_{i=1}^{n} p_i'$, with $p_i' = 1 / o_i'$ and $a_i = p_i \left( z + (1 - z) p_i \right)$,
subject to the constraints:
1. $1 = \sum_{i=1}^{n} o_i' a_i$
    - The coverage, across all outcomes simultaneously
2. $0 < p_i' < 1$ for all $i$.
    - Bounds for the produced probabilities, if they are above one, the odds ($o' = \frac{1}{p'}$) would be below 1, which would be a guranteed loss for the bettor.

This is called a **constrained optimization problem**. It is solved using the **method of Lagrange multipliers**. 

Following Shin (1992) [[4]](#ref-shin1992) this leaves the optimal solution as
$$
\fcolorbox{#d98773}{transparent}{$
\begin{aligned}
    p_i' &= 
    \sqrt{a_i} \sum_{j=1}^{n} \sqrt{a_j} \\
    B &= \left( \sum_{i=1}^{n} \sqrt{a_i} \right)^2 \\
    \mathbb{E}[\substack{\text{profit for} \\ \text{BM on event}}] &= 0
\end{aligned}$}
$$

which is the **interior solution**. Interior in the sense, that it makes sense for modified probabilites above 0 and below 1. It can get above 1 in certain scenarios, in which case 1 is the optimal modified probability, called the **corner solution** for that outcome. Well handle these cases in a later section.


| What we give | What we get |
| --- | --- |
| $z, p_i, E=0$ | $p_i', B$ | 


### (3) In Shin's model: Cover for insiders while maximizing the expected profit for the bookmaker, given a fixed overround

Previously, we looked wanted to cover for insiders, with the lowest possible B. 
Now, we will introduce a condition, where the Booksum has to stay below a certain value, and remove the condition of fixing the expected profit per game at 0, instead, now our goal is to maximize it.

This works very similar to before:

We want to maximize $\mathbb{E}[\text{profit for BM on event}] = 1 - \sum_{i=1}^{n} o_i' a_i$, with $p_i' = 1 / o_i'$ and $a_i = p_i \left( z + (1 - z) p_i \right)$,
subject to the constraints:
1. $B = \sum_{i=1}^{n} p_i' \leq B_{max}$
    - the booksum has to stay below $B_{max}$
2. $0 < p_i' < 1$ for all $i$.
    - same bounds as in previous method

This is again a constrained optimization problem, and following Shin (1992) [[4]](#ref-shin1992) the optimal solution to it is

$$
\fcolorbox{#d98773}{transparent}{$
\begin{aligned}
    p_i' &= \frac{\sqrt{a_i} \, B_{max}}{\sum_{j=1}^{n} \sqrt{a_j}} \\ B&=B_{max} \\ 
    \mathbb{E}[\substack{\text{profit for} \\ \text{BM on event}}] &= 1 - \frac{\left( \sum_{i=1}^{n} \sqrt{a_i} \right)^2}{B_{max}} 
\end{aligned}$}
$$


| What we give | What we get |
| --- | --- |
| $z, p_i, B$ | $p_i', E$ | 

<hr style="margin-top: 40px">

So, a little summary on the 3 approaches: From optimized for booksum, to optimized for profit, with the trivial solution from the start in the middle.

| section | $B$ | $\mathbb{E}[\text{profit BM per game}]$ |
| --- | --- | --- |
| (2) smallest possible B, at profit=0, covering for each game | $\left( \sum_{i=1}^{n} \sqrt{a_i} \right)^2 = 1.0875$ | $0$ |
| (1) covering for each outcome | $1.1$ | $0$ |
| (3) biggest possible profit, at B=1.1, covering for each game | $1.1$ | $+0.0114$ |

## *Shins method*: Find the true probabilities from the modified odds

Say we now observer shin odds, and want to find the underlying true probabilities.

We have formulas for how to modify $p_i$ to $p_i'$. We have the Booksum and expected profit for eahc method aswell. Lets just quickly restate this in a table:

| Method | $p_i'$ | $B$ | $\mathbb{E}[\text{profit BM per game}]$ |
| --- | --- | --- | --- |
| (1) covering for each outcome | $p_i' = z + (1 - z) p_i$ | $1 + (n - 1) z$ | $0$ |
| (2) smallest possible B, at profit=0, covering for each game | $p_i' = \sqrt{a_i} \sum_{j=1}^{n} \sqrt{a_j}$ | $\left( \sum_{i=1}^{n} \sqrt{a_i} \right)^2$ | $0$ |
| (3) biggest possible profit, at $B_{max}$, covering for each game | $p_i' = \frac{\sqrt{a_i} \, B_{max}}{\sum_{j=1}^{n} \sqrt{a_j}}$ | $B_{max}$ | $1 - \dfrac{\left( \sum_{i=1}^{n} \sqrt{a_i} \right)^2}{B_{max}}$ |

Recall: $a_i = p_i \left( z + (1 - z) p_i \right)$

To get to a fomula for $p_i$, for method (1), we can just solve $p_i' = z + (1 - z) p_i$ for $p_i$:

$$
p_i' = z + (1 - z) p_i \\
\implies p_i = \frac{p_i' - z}{1 - z}
$$

<hr style="margin-top: 40px">

To get to a fomula for $p_i$, for method (2) and (3), it easiest to express it first in terms of the solution contianing $a_i$, and then finding expressions for $a_i$ in terms of $p_i'$ and $B$, depending on the method.

So, for method (2), we have $p_i' = \sqrt{a_i} \sum_{j=1}^{n} \sqrt{a_j}$, and $B = \left( \sum_{i=1}^{n} \sqrt{a_i} \right)^2$, so we can express $a_i$ as:

$$
p_i' = \sqrt{a_i} \sum_{j=1}^{n} \sqrt{a_j} \\
\begin{aligned}
\Leftrightarrow \sqrt{a_i} &= \frac{p_i'}{\sum_{j=1}^{n} \sqrt{a_j}} \\
           &= \frac{p_i'}{\sqrt{B}} \\
\implies a_i &= \fcolorbox{#d98773}{transparent}{$ \frac{p_i'^2}{B} $}

\end{aligned}
$$

Recovering the true probabilities and z from quoted odds in this way is what the literature calls Shin's method (Shin, 1992) [[4]](#ref-shin1992). The iterative inversion itself is due to Jullien and Salanié (1994) [[5]](#ref-jullien1994), and Clarke et al. (2017) [[2]](#ref-clarke2017) explain the method a bit simpler.

For method (3), we have $p_i' = \frac{\sqrt{a_i} \, B_{max}}{\sum_{j=1}^{n} \sqrt{a_j}}$, and $E = 1 - \dfrac{\left( \sum_{i=1}^{n} \sqrt{a_i} \right)^2}{B_{max}}$, so we can express $a_i$ as:

$$
p_i' = \frac{\sqrt{a_i} \, B_{max}}{\sum_{j=1}^{n} \sqrt{a_j}} \\
\begin{aligned}
\Leftrightarrow \sqrt{a_i} &= \frac{p_i' \sum_{j=1}^{n} \sqrt{a_j}}{B_{max}} | ()^2 \\ 
                a_i &= \frac{p_i'^2 \left( \sum_{j=1}^{n} \sqrt{a_j} \right)^2}{B_{max}^2} \\
                a_i &= \frac{p_i'^2 (1 - E) B_{max}}{B_{max}^2} \\
           
    \implies a_i &= \fcolorbox{#d98773}{transparent}{$ \frac{p_i'^2 (1 - E)}{B_{max}} $}
\end{aligned}
$$

Notice, how method 2 is a special case of method 3, where $E = 0$ and $B_{max} = B$.

Okay, now we have $a_i$ in terms of $p_i'$ and $B$ or $E$, depending on the method. Now we can just solve $a_i$ for $p_i$:

$$
a_i = p_i \left( z + (1 - z) p_i \right) \\
a_i = z p_i + (1 - z) p_i^2 \\
$$
This is a quadratic equation in $p_i$, so we can solve it with the quadratic formula:

$$
\begin{aligned}
\Leftrightarrow z p_i + (1 - z) p_i^2 - a_i &= 0 \\
\implies p_i &= \frac{-z + \sqrt{z^2 + 4 (1 - z) a_i}}{2 (1 - z)} \\
\end{aligned}
$$

Now, for method (2), we can plug in $a_i = \frac{p_i'^2}{B}$, and for method (3), we can plug in $a_i = \frac{p_i'^2 (1 - E)}{B_{max}}$. Now we have n equations and unkowns $p_i$ (n times), $z$ and for method (3), even additonally $E$.

We need one more equation, which is $\sum_{i=1}^{n} p_i = 1$. With that, for method (2), we can write each $p_i$ as a function of $z$, so $p_i(z)$ and them sum them to one: $\sum_{i=1}^{n} p_i(z) = 1$. We now have to solve it numerically for $z$, because $z$ is inside roots in the sum. When we have $z$, we can simply calculate $p_i$.

For method (3), we do essentially the same thing, but since we have another unknown variable, the profit $E$, we'd have to decide to either assume a value for $z$ or $E$. In the literature, only the inversion of method (2) is discussed: there $E=0$ is assumed (zero expected profit) and $z$ is the unknown that gets estimated.

## Edge case: pinning outcomes when the interior solution is not a working odd

## How much do all previous methods loose to insiders?

## Values in practice

## References

1. <a id="ref-clarke2016"></a>Clarke, S. R. (2016). Adjusting true odds to allow for vigorish. In Proceedings of the 13th Australasian Conference on Mathematics and Computers in Sport (pp. 111-115). https://doi.org/10.25916/sut.26228552
2. <a id="ref-clarke2017"></a>Clarke, S., Kovalchik, S. & Ingram, M. (2017). Adjusting Bookmaker’s Odds to Allow for Overround. American Journal Of Sports Science, 5(6), 45–49. https://doi.org/10.11648/j.ajss.20170506.12 
3. <a id="ref-shin1991"></a>Shin, H. S. (1991). Optimal betting odds against insider traders. The Economic Journal, 101(408), 1179–1185. https://doi.org/10.2307/2234434 
4. <a id="ref-shin1992"></a>Shin, H. S. (1992). Prices of State Contingent Claims with Insider Traders, and the Favourite-Longshot Bias. The Economic Journal, 102(411), 426–435. https://doi.org/10.2307/2234526
5. <a id="ref-jullien1994"></a>Jullien, B. & Salanié, B. (1994). Measuring the Incidence of Insider Trading: A Comment on Shin. The Economic Journal, 104(427), 1418–1419. https://doi.org/10.2307/2235458