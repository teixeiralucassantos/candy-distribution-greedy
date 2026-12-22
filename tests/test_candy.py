import random

from candy_distribution_greedy import candy_distribution, minimum_candies


def _is_valid(ratings, candies):
    n = len(ratings)
    if any(c < 1 for c in candies):
        return False
    for i in range(n):
        if i > 0 and ratings[i] > ratings[i - 1] and candies[i] <= candies[i - 1]:
            return False
        if i < n - 1 and ratings[i] > ratings[i + 1] and candies[i] <= candies[i + 1]:
            return False
    return True


def _brute_force_minimum(ratings):
    n = len(ratings)
    best = [None]
    max_candy = n + 1

    def recurse(i, assignment):
        if best[0] is not None and sum(assignment) >= best[0]:
            return
        if i == n:
            if _is_valid(ratings, assignment):
                total = sum(assignment)
                if best[0] is None or total < best[0]:
                    best[0] = total
            return
        for c in range(1, max_candy + 1):
            recurse(i + 1, assignment + [c])

    recurse(0, [])
    return best[0]


class TestKnownExamples:
    def test_a_valley_shape(self):
        assert minimum_candies([1, 0, 2]) == 5

    def test_a_plateau_at_the_end(self):
        assert minimum_candies([1, 2, 2]) == 4

    def test_an_empty_line_needs_no_candy(self):
        assert minimum_candies([]) == 0

    def test_a_single_child_needs_exactly_one_candy(self):
        assert minimum_candies([5]) == 1

    def test_all_equal_ratings_need_one_candy_each(self):
        assert minimum_candies([3, 3, 3]) == 3


class TestDistributionValidity:
    def test_the_returned_distribution_satisfies_both_rules(self):
        """Every child has at least 1 candy, and any child rated
        higher than an immediate neighbor has strictly more candy
        than that neighbor - checked directly against the
        distribution candy_distribution actually returns, not just
        its total."""
        rng = random.Random(5)
        for _ in range(100):
            ratings = [rng.randint(0, 5) for _ in range(rng.randint(1, 15))]
            distribution = candy_distribution(ratings)
            assert _is_valid(ratings, distribution)
            assert sum(distribution) == minimum_candies(ratings)


class TestRandomStressAgainstExhaustiveSearch:
    def test_small_random_cases_match_an_exhaustive_minimizer(self):
        """The core correctness property: the two-pass greedy
        total must match an exhaustive search over candy
        assignments (bounded, since this only scales to small n) -
        confirming the elementwise maximum of the two one-
        directional passes really does produce the minimum valid
        total, not merely *a* valid total."""
        rng = random.Random(1)
        for _ in range(30):
            ratings = [rng.randint(0, 3) for _ in range(rng.randint(1, 5))]
            assert minimum_candies(ratings) == _brute_force_minimum(ratings)
