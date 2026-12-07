# Interview coding sandbox

## Data structure drills

Implement the stubs in [src/data_structures](src/data_structures). Pick a singly linked list, doubly linked list, max heap, hash map, binary search tree, trie, or union-find.

```sh
make test-data-structures-doubly-linked-list
make reset-data-structures-doubly-linked-list
make test-data-structures
make reset-data-structures
```

Run these from `interview-prep/sandbox`. Use the module name with hyphens for a single-drill target. `make test` includes both tracks, and `make reset` restores all stubs.

## Grind 75

[Default Grind 75 plan](https://www.techinterviewhandbook.org/grind75/).
Stubs are in [src/grind75](src/grind75). In `g01_lc0001_two_sum.py`, `g01` is the Grind 75 position and `lc0001` is the LeetCode number.

Local methods and arguments use `snake_case`. Use LeetCode’s original method names when submitting there.

Run these from `interview-prep/sandbox`. Replace `two-sum` with the problem's LeetCode URL slug.

- `make test-grind75-two-sum` runs one problem’s tests.
- `make reset-grind75-two-sum` restores one stub.
- `make test-grind75` runs all Grind 75 tests.
- `make reset-grind75` restores all 75 stubs.
- `make help` lists the available targets.

### Easy

- 01 · [#1 Two Sum](https://leetcode.com/problems/two-sum/)
- 02 · [#20 Valid Parentheses](https://leetcode.com/problems/valid-parentheses/)
- 03 · [#21 Merge Two Sorted Lists](https://leetcode.com/problems/merge-two-sorted-lists/)
- 04 · [#121 Best Time To Buy And Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/)
- 05 · [#125 Valid Palindrome](https://leetcode.com/problems/valid-palindrome/)
- 06 · [#226 Invert Binary Tree](https://leetcode.com/problems/invert-binary-tree/)
- 07 · [#242 Valid Anagram](https://leetcode.com/problems/valid-anagram/)
- 08 · [#704 Binary Search](https://leetcode.com/problems/binary-search/)
- 09 · [#733 Flood Fill](https://leetcode.com/problems/flood-fill/)
- 10 · [#235 Lowest Common Ancestor Of A Binary Search Tree](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/)
- 11 · [#110 Balanced Binary Tree](https://leetcode.com/problems/balanced-binary-tree/)
- 12 · [#141 Linked List Cycle](https://leetcode.com/problems/linked-list-cycle/)
- 13 · [#232 Implement Queue Using Stacks](https://leetcode.com/problems/implement-queue-using-stacks/)
- 14 · [#278 First Bad Version](https://leetcode.com/problems/first-bad-version/)
- 15 · [#383 Ransom Note](https://leetcode.com/problems/ransom-note/)
- 16 · [#70 Climbing Stairs](https://leetcode.com/problems/climbing-stairs/)
- 17 · [#409 Longest Palindrome](https://leetcode.com/problems/longest-palindrome/)
- 18 · [#206 Reverse Linked List](https://leetcode.com/problems/reverse-linked-list/)
- 19 · [#169 Majority Element](https://leetcode.com/problems/majority-element/)
- 20 · [#67 Add Binary](https://leetcode.com/problems/add-binary/)
- 21 · [#543 Diameter Of Binary Tree](https://leetcode.com/problems/diameter-of-binary-tree/)
- 22 · [#876 Middle Of The Linked List](https://leetcode.com/problems/middle-of-the-linked-list/)
- 23 · [#104 Maximum Depth Of Binary Tree](https://leetcode.com/problems/maximum-depth-of-binary-tree/)
- 24 · [#217 Contains Duplicate](https://leetcode.com/problems/contains-duplicate/)

### Medium

- 25 · [#53 Maximum Subarray](https://leetcode.com/problems/maximum-subarray/)
- 26 · [#57 Insert Interval](https://leetcode.com/problems/insert-interval/)
- 27 · [#542 01 Matrix](https://leetcode.com/problems/01-matrix/)
- 28 · [#973 K Closest Points To Origin](https://leetcode.com/problems/k-closest-points-to-origin/)
- 29 · [#3 Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/)
- 30 · [#15 3Sum](https://leetcode.com/problems/3sum/)
- 31 · [#102 Binary Tree Level Order Traversal](https://leetcode.com/problems/binary-tree-level-order-traversal/)
- 32 · [#133 Clone Graph](https://leetcode.com/problems/clone-graph/)
- 33 · [#150 Evaluate Reverse Polish Notation](https://leetcode.com/problems/evaluate-reverse-polish-notation/)
- 34 · [#207 Course Schedule](https://leetcode.com/problems/course-schedule/)
- 35 · [#208 Implement Trie (Prefix Tree)](https://leetcode.com/problems/implement-trie-prefix-tree/)
- 36 · [#322 Coin Change](https://leetcode.com/problems/coin-change/)
- 37 · [#238 Product Of Array Except Self](https://leetcode.com/problems/product-of-array-except-self/)
- 38 · [#155 Min Stack](https://leetcode.com/problems/min-stack/)
- 39 · [#98 Validate Binary Search Tree](https://leetcode.com/problems/validate-binary-search-tree/)
- 40 · [#200 Number Of Islands](https://leetcode.com/problems/number-of-islands/)
- 41 · [#994 Rotting Oranges](https://leetcode.com/problems/rotting-oranges/)
- 42 · [#33 Search In Rotated Sorted Array](https://leetcode.com/problems/search-in-rotated-sorted-array/)
- 43 · [#39 Combination Sum](https://leetcode.com/problems/combination-sum/)
- 44 · [#46 Permutations](https://leetcode.com/problems/permutations/)
- 45 · [#56 Merge Intervals](https://leetcode.com/problems/merge-intervals/)
- 46 · [#236 Lowest Common Ancestor Of A Binary Tree](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/)
- 47 · [#981 Time Based Key Value Store](https://leetcode.com/problems/time-based-key-value-store/)
- 48 · [#721 Accounts Merge](https://leetcode.com/problems/accounts-merge/)
- 49 · [#75 Sort Colors](https://leetcode.com/problems/sort-colors/)
- 50 · [#139 Word Break](https://leetcode.com/problems/word-break/)
- 51 · [#416 Partition Equal Subset Sum](https://leetcode.com/problems/partition-equal-subset-sum/)
- 52 · [#8 String to Integer (atoi)](https://leetcode.com/problems/string-to-integer-atoi/)
- 53 · [#54 Spiral Matrix](https://leetcode.com/problems/spiral-matrix/)
- 54 · [#78 Subsets](https://leetcode.com/problems/subsets/)
- 55 · [#199 Binary Tree Right Side View](https://leetcode.com/problems/binary-tree-right-side-view/)
- 56 · [#5 Longest Palindromic Substring](https://leetcode.com/problems/longest-palindromic-substring/)
- 57 · [#62 Unique Paths](https://leetcode.com/problems/unique-paths/)
- 58 · [#105 Construct Binary Tree From Preorder And Inorder Traversal](https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/)
- 59 · [#11 Container With Most Water](https://leetcode.com/problems/container-with-most-water/)
- 60 · [#17 Letter Combinations Of A Phone Number](https://leetcode.com/problems/letter-combinations-of-a-phone-number/)
- 61 · [#79 Word Search](https://leetcode.com/problems/word-search/)
- 62 · [#438 Find All Anagrams In A String](https://leetcode.com/problems/find-all-anagrams-in-a-string/)
- 63 · [#310 Minimum Height Trees](https://leetcode.com/problems/minimum-height-trees/)
- 64 · [#621 Task Scheduler](https://leetcode.com/problems/task-scheduler/)
- 65 · [#146 LRU Cache](https://leetcode.com/problems/lru-cache/)
- 66 · [#230 Kth Smallest Element In A BST](https://leetcode.com/problems/kth-smallest-element-in-a-bst/)

### Hard

- 67 · [#76 Minimum Window Substring](https://leetcode.com/problems/minimum-window-substring/)
- 68 · [#297 Serialize And Deserialize Binary Tree](https://leetcode.com/problems/serialize-and-deserialize-binary-tree/)
- 69 · [#42 Trapping Rain Water](https://leetcode.com/problems/trapping-rain-water/)
- 70 · [#295 Find Median From Data Stream](https://leetcode.com/problems/find-median-from-data-stream/)
- 71 · [#127 Word Ladder](https://leetcode.com/problems/word-ladder/)
- 72 · [#224 Basic Calculator](https://leetcode.com/problems/basic-calculator/)
- 73 · [#1235 Maximum Profit In Job Scheduling](https://leetcode.com/problems/maximum-profit-in-job-scheduling/)
- 74 · [#23 Merge K Sorted Lists](https://leetcode.com/problems/merge-k-sorted-lists/)
- 75 · [#84 Largest Rectangle In Histogram](https://leetcode.com/problems/largest-rectangle-in-histogram/)
