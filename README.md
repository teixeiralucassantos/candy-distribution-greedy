# candy-distribution-greedy

Minimum candy distribution, built entirely from scratch via a
two-pass greedy sweep: every child in a line gets at least 1
candy, and any child rated higher than an immediate neighbor gets
strictly more candy than that neighbor - minimized in O(n) with
two linear passes.

## Decisions worth knowing

- **Each of the two rules is a one-directional constraint**, so
  each gets its own dedicated pass: left to right enforces "more
  than my left neighbor if I rate higher," right to left enforces
  "more than my right neighbor if I rate higher." A single
  combined pass cannot work, because by the time it reaches a
  child it cannot yet know whether that child will also need to
  beat a neighbor that comes *later* in the line.
- **The elementwise maximum of the two passes gives the minimum
  total satisfying both rules simultaneously** - minimum because
  no smaller value at any position could still satisfy whichever
  of the two one-directional constraints produced that position's
  larger half; taking the max is not an approximation, it is
  exactly what's needed.
- **`minimum_candies` is just `sum(candy_distribution(ratings))`**
  - the actual distribution is always computed, because the
  minimum total has no simpler closed form that doesn't go through
  actually working out everyone's candy count.

## Usage

```python
from candy_distribution_greedy import candy_distribution, minimum_candies

minimum_candies([1, 0, 2])      # 5
candy_distribution([1, 0, 2])   # [2, 1, 2]
```

## Tests

`pytest` (7 tests) plus an end-to-end demo: a sticker-distribution-
by-exam-score scenario, the two classic textbook examples,
degenerate cases, and 30 small random rating sequences matched
against an exhaustive search over every possible candy assignment.

- `test_small_random_cases_match_an_exhaustive_minimizer` is the
  strongest available correctness check - confirming the two-pass
  greedy approach finds the true minimum, not merely *a* valid
  distribution, verified against brute force (necessarily bounded
  to small inputs, since exhaustive search over candy counts
  doesn't scale).
- `test_the_returned_distribution_satisfies_both_rules` checks the
  distribution itself against both fairness rules directly, rather
  than trusting the total alone to imply a valid distribution
  exists.

## Known limitations

- The exhaustive-search stress test is necessarily limited to
  small rating sequences (up to 5 children); larger inputs rely on
  the hand-picked classic examples and the direct rule-validity
  check instead of brute-force verification.
- Ratings are assumed to be ordinary comparable numbers; no
  special handling exists for ties beyond "equal ratings impose no
  ordering constraint between neighbors."
