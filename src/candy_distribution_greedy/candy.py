"""Minimum candy distribution, built from scratch via a two-pass
greedy sweep: children stand in a line, each with a rating; every
child must get at least 1 candy, and any child with a strictly
higher rating than an immediate neighbor must get strictly more
candy than that neighbor. Finds the minimum total candy count
satisfying both rules, in O(n) time with two linear passes."""

from __future__ import annotations

__all__ = ["minimum_candies", "candy_distribution"]


def candy_distribution(ratings: list[int]) -> list[int]:
    """Returns one valid candy distribution (a list, one count per
    child) satisfying both rules with the minimum possible total.

    Each rule is a *local*, one-directional constraint - "more
    than my left neighbor if I rate higher" and "more than my
    right neighbor if I rate higher" - so it is handled with its
    own dedicated left-to-right and right-to-left pass rather than
    together in one pass: a single pass can satisfy one direction's
    constraint as it goes, but by the time it reaches a child it
    cannot yet know whether that child will also need to beat a
    neighbor that comes *later*. Taking the elementwise maximum of
    the two one-directional passes gives the minimum count that
    satisfies both simultaneously - minimum because no smaller
    value at any position could still satisfy whichever of the two
    constraints produced that position's larger half.
    """
    if not ratings:
        return []

    n = len(ratings)
    candies = [1] * n

    for i in range(1, n):
        if ratings[i] > ratings[i - 1]:
            candies[i] = candies[i - 1] + 1

    for i in range(n - 2, -1, -1):
        if ratings[i] > ratings[i + 1]:
            candies[i] = max(candies[i], candies[i + 1] + 1)

    return candies


def minimum_candies(ratings: list[int]) -> int:
    """The minimum total number of candies needed across all
    children."""
    return sum(candy_distribution(ratings))
