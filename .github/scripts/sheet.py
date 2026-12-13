"""Practice sheet: category folder -> (display name, core problem slugs in order)."""

SHEET = [
    ("01-Arrays-and-Hashing", "Arrays & Hashing", [
        "contains-duplicate", "valid-anagram", "two-sum", "group-anagrams",
        "top-k-frequent-elements", "encode-and-decode-strings",
        "product-of-array-except-self", "valid-sudoku", "longest-consecutive-sequence",
    ]),
    ("02-Two-Pointers", "Two Pointers", [
        "valid-palindrome", "two-sum-ii-input-array-is-sorted", "3sum",
        "container-with-most-water", "trapping-rain-water",
    ]),
    ("03-Sliding-Window", "Sliding Window", [
        "best-time-to-buy-and-sell-stock", "longest-substring-without-repeating-characters",
        "longest-repeating-character-replacement", "permutation-in-string",
        "minimum-window-substring", "sliding-window-maximum",
    ]),
    ("04-Stack", "Stack", [
        "valid-parentheses", "min-stack", "evaluate-reverse-polish-notation",
        "generate-parentheses", "daily-temperatures", "car-fleet",
        "largest-rectangle-in-histogram",
    ]),
    ("05-Binary-Search", "Binary Search", [
        "binary-search", "search-a-2d-matrix", "koko-eating-bananas",
        "find-minimum-in-rotated-sorted-array", "search-in-rotated-sorted-array",
        "time-based-key-value-store", "median-of-two-sorted-arrays",
    ]),
    ("06-Linked-List", "Linked List", [
        "reverse-linked-list", "merge-two-sorted-lists", "linked-list-cycle",
        "reorder-list", "remove-nth-node-from-end-of-list", "copy-list-with-random-pointer",
        "add-two-numbers", "find-the-duplicate-number", "lru-cache",
        "merge-k-sorted-lists", "reverse-nodes-in-k-group",
    ]),
    ("07-Trees", "Trees", [
        "invert-binary-tree", "maximum-depth-of-binary-tree", "diameter-of-binary-tree",
        "balanced-binary-tree", "same-tree", "subtree-of-another-tree",
        "lowest-common-ancestor-of-a-binary-search-tree", "binary-tree-level-order-traversal",
        "binary-tree-right-side-view", "count-good-nodes-in-binary-tree",
        "validate-binary-search-tree", "kth-smallest-element-in-a-bst",
        "construct-binary-tree-from-preorder-and-inorder-traversal",
        "binary-tree-maximum-path-sum", "serialize-and-deserialize-binary-tree",
    ]),
    ("08-Tries", "Tries", [
        "implement-trie-prefix-tree", "design-add-and-search-words-data-structure",
        "word-search-ii",
    ]),
    ("09-Heap-Priority-Queue", "Heap / Priority Queue", [
        "kth-largest-element-in-a-stream", "last-stone-weight", "k-closest-points-to-origin",
        "kth-largest-element-in-an-array", "task-scheduler", "design-twitter",
        "find-median-from-data-stream",
    ]),
    ("10-Backtracking", "Backtracking", [
        "subsets", "combination-sum", "combination-sum-ii", "permutations", "subsets-ii",
        "word-search", "palindrome-partitioning", "letter-combinations-of-a-phone-number",
        "n-queens",
    ]),
    ("11-Graphs", "Graphs", [
        "number-of-islands", "max-area-of-island", "clone-graph", "walls-and-gates",
        "rotting-oranges", "pacific-atlantic-water-flow", "surrounded-regions",
        "course-schedule", "course-schedule-ii", "graph-valid-tree",
        "number-of-connected-components-in-an-undirected-graph", "redundant-connection",
        "word-ladder",
    ]),
    ("12-Advanced-Graphs", "Advanced Graphs", [
        "reconstruct-itinerary", "min-cost-to-connect-all-points", "network-delay-time",
        "swim-in-rising-water", "alien-dictionary", "cheapest-flights-within-k-stops",
    ]),
    ("13-1D-Dynamic-Programming", "1-D Dynamic Programming", [
        "climbing-stairs", "min-cost-climbing-stairs", "house-robber", "house-robber-ii",
        "longest-palindromic-substring", "palindromic-substrings", "decode-ways",
        "coin-change", "maximum-product-subarray", "word-break",
        "longest-increasing-subsequence", "partition-equal-subset-sum",
    ]),
    ("14-2D-Dynamic-Programming", "2-D Dynamic Programming", [
        "unique-paths", "longest-common-subsequence",
        "best-time-to-buy-and-sell-stock-with-cooldown", "coin-change-ii", "target-sum",
        "interleaving-string", "longest-increasing-path-in-a-matrix",
        "distinct-subsequences", "edit-distance", "burst-balloons",
        "regular-expression-matching",
    ]),
    ("15-Greedy", "Greedy", [
        "maximum-subarray", "jump-game", "jump-game-ii", "gas-station", "hand-of-straights",
        "merge-triplets-to-form-target-triplet", "partition-labels",
        "valid-parenthesis-string",
    ]),
    ("16-Intervals", "Intervals", [
        "insert-interval", "merge-intervals", "non-overlapping-intervals", "meeting-rooms",
        "meeting-rooms-ii", "minimum-interval-to-include-each-query",
    ]),
    ("17-Math-and-Geometry", "Math & Geometry", [
        "rotate-image", "spiral-matrix", "set-matrix-zeroes", "happy-number", "plus-one",
        "powx-n", "multiply-strings", "detect-squares",
    ]),
    ("18-Bit-Manipulation", "Bit Manipulation", [
        "single-number", "number-of-1-bits", "counting-bits", "reverse-bits",
        "missing-number", "sum-of-two-integers", "reverse-integer",
    ]),
]

OTHERS = ("19-Others", "Others")

# For problems outside the core list: LeetCode topic tag -> category folder.
# Checked in this order, so more specific topics win (e.g. Bit Manipulation over Math).
TOPIC_PRIORITY = [
    ("Trie", "08-Tries"),
    ("Linked List", "06-Linked-List"),
    ("Sliding Window", "03-Sliding-Window"),
    ("Two Pointers", "02-Two-Pointers"),
    ("Binary Search", "05-Binary-Search"),
    ("Heap (Priority Queue)", "09-Heap-Priority-Queue"),
    ("Backtracking", "10-Backtracking"),
    ("Shortest Path", "12-Advanced-Graphs"),
    ("Minimum Spanning Tree", "12-Advanced-Graphs"),
    ("Topological Sort", "11-Graphs"),
    ("Union Find", "11-Graphs"),
    ("Graph", "11-Graphs"),
    ("Binary Search Tree", "07-Trees"),
    ("Binary Tree", "07-Trees"),
    ("Tree", "07-Trees"),
    ("Dynamic Programming", "13-1D-Dynamic-Programming"),
    ("Greedy", "15-Greedy"),
    ("Monotonic Stack", "04-Stack"),
    ("Stack", "04-Stack"),
    ("Bit Manipulation", "18-Bit-Manipulation"),
    ("Geometry", "17-Math-and-Geometry"),
    ("Math", "17-Math-and-Geometry"),
    ("Matrix", "17-Math-and-Geometry"),
    ("Hash Table", "01-Arrays-and-Hashing"),
    ("String", "01-Arrays-and-Hashing"),
    ("Array", "01-Arrays-and-Hashing"),
]
