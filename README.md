# range_minimum_query_tools

Preprocess an array once, then answer minimum-value queries over arbitrary
half-open intervals in constant time.

## Usage

```python
from range_minimum_query_tools import RangeMinimumQuery

rmq = RangeMinimumQuery([3.0, 1.0, 4.0, 1.0, 5.0, 9.0, 2.0, 6.0])

# query(left, right) returns the minimum of array[left:right]
assert rmq.query(0, 8) == 1.0
assert rmq.query(2, 3) == 4.0
assert rmq.query(6, 8) == 2.0
assert len(rmq) == 8
```

## Why this exists

Scanning an interval to find its minimum costs O(n) per query.  When the same
array is queried many times, that cost dominates.  A sparse table pays O(n log n)
up front and then answers each query in O(1) by combining two overlapping
power-of-two blocks.  The overlap is harmless because `min` is idempotent.

The trade-off is memory: the table stores roughly `n log n` values.  For small
arrays, or arrays queried only a handful of times, a plain scan is cheaper.  This
library targets the many-query case.

## The awkward edge

Intervals are half-open.  `query(left, right)` covers `array[left]` through
`array[right - 1]`; `right` itself is excluded.  This matches Python slicing and
removes the off-by-one ambiguity of closed intervals, but it means `query(i, i)`
is empty and raises `IndexError` rather than returning `array[i]`.  An empty
underlying array is allowed to be constructed, but querying it raises
`ValueError` because no element exists to return.

Invalid bounds (`left < 0`, `right > len(array)`, or `left >= right`) raise
`IndexError`.
