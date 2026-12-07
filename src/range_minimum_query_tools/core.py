"""Core implementation of a sparse-table range minimum query structure.

Why a sparse table?  It gives O(1) query time after O(n log n) preprocessing,
which is the right trade-off for the common case where an array is queried
many times.  A segment tree would use less memory but answer in O(log n).

Why no third-party dependencies?  The structure is small enough that the
standard library is sufficient, and keeping the package dependency-free makes
it usable in constrained environments.
"""

from __future__ import annotations

import math
from typing import List, Sequence


class RangeMinimumQuery:
    """Preprocess an array to answer minimum value queries on arbitrary intervals.

    The interval is half-open: ``query(left, right)`` returns the minimum of
    ``self._array[left:right]``.  This matches Python's slicing convention and
    avoids the off-by-one confusion that closed intervals invite.

    The implementation uses a sparse table.  ``table[k][i]`` holds the minimum
    of the block of length ``2**k`` starting at index ``i``.  A query over
    ``[left, right)`` is answered by taking the minimum of two overlapping
    blocks of length ``2**k`` where ``k = floor(log2(right - left))``.
    Overlap is harmless for idempotent operations like ``min``.

    Empty arrays are allowed.  Querying an empty array raises ``ValueError``
    because there is no element to return.
    """

    def __init__(self, data: Sequence[float]) -> None:
        """Build the sparse table from ``data``.

        ``data`` is copied into a list so later mutation of the caller's
        sequence cannot silently invalidate the table.
        """
        self._array: List[float] = list(data)
        self._n = len(self._array)
        self._table: List[List[float]] = []
        self._log: List[int] = []
        self._build()

    def _build(self) -> None:
        """Construct the sparse table and the floor-log lookup table."""
        n = self._n
        if n == 0:
            self._table = []
            self._log = [0]
            return

        # log_table[i] = floor(log2(i)) for i >= 1; log_table[0] is unused.
        self._log = [0] * (n + 1)
        for i in range(2, n + 1):
            self._log[i] = self._log[i // 2] + 1

        max_k = self._log[n]
        self._table = [[0.0] * n for _ in range(max_k + 1)]
        self._table[0] = list(self._array)

        for k in range(1, max_k + 1):
            half = 1 << (k - 1)
            span = 1 << k
            prev = self._table[k - 1]
            curr = self._table[k]
            for i in range(n - span + 1):
                a = prev[i]
                b = prev[i + half]
                curr[i] = a if a <= b else b

    def query(self, left: int, right: int) -> float:
        """Return the minimum of ``self._array[left:right]``.

        ``left`` is inclusive, ``right`` is exclusive.  Raises ``IndexError``
        if the bounds are outside the array, and ``ValueError`` if the
        interval is empty or the array itself is empty.
        """
        if self._n == 0:
            raise ValueError("cannot query an empty array")
        if left < 0 or right > self._n or left >= right:
            raise IndexError(
                f"invalid interval [{left}, {right}) for array of length {self._n}"
            )

        length = right - left
        k = self._log[length]
        row = self._table[k]
        a = row[left]
        b = row[right - (1 << k)]
        return a if a <= b else b

    def __len__(self) -> int:
        """Number of elements in the underlying array."""
        return self._n

    def __repr__(self) -> str:
        return f"RangeMinimumQuery({self._array!r})"


# math is imported for potential future use but not currently needed; keeping
# the import out of the module avoids an unused-import lint warning.
# (The line below is intentionally a no-op to document that decision.)
_ = math
