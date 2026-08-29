from typing import Any, Callable

"""
BACKTRACKING
============

Backtracking is a depth-first search technique for exploring a search space of
partial decisions. It is most useful when a problem asks you to:

- generate all valid combinations, permutations, subsets, or boards
- find one valid arrangement under constraints. Example: N-Queens, Sudoku, Word Search
- search over a tree of decisions with pruning
- build solutions incrementally and undo choices when a branch fails

The mental model is simple:

1. Choose a candidate.
2. Recurse on the smaller problem.
3. Undo the choice.
4. Prune branches that cannot lead to a valid answer.


TIME COMPLEXITY SUMMARY
-----------------------

Backtracking complexity depends on the size of the search tree, not just the
size of the input.

- State space size: how many partial states can exist
- Branching factor: how many options each state can branch into
- Depth: how many decisions are made before a solution is complete
- Pruning: how much of the tree is cut off early

Common patterns for both time and space complexity:

- Subsets: O(N * 2^N)
- Permutations: O(N * N!)
- Combination sum style search. O(k * C(N, k)). (Polinomial to the factor of k, approximately N to the power of k)
- N-Queens: exponential O(n!) with strong pruning
- Sudoku: exponential worst case, but pruning makes practical solving fast

> Notes: For subsets, Pick / Don't Pick (2 choices on each step).

Space complexity usually includes:

- recursion depth
- current path / board / assignment
- auxiliary bookkeeping such as used sets or column masks

Most interview answers can be summarized as:

- Time: O(number of explored states / nodes in the search tree)
- Space: O(depth of recursion + auxiliary state)

Tricks:
- To remove duplicates, sort the input and skip duplicates in the recursion 
   - (if candidates[i] == candidates[i - 1] and i > 0 **for permutations or**  i > startIndex **for combinations**): continue
- Permutations: [1, 2, 3] -> [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]
   - Loop over all choices and skip used elements with a boolean array (used = [False] * len(candidates)).
- Combinations/Subsets: [1, 2, 3] -> [[1], [2], [3], [1, 2], [1, 3], [2, 3], [1, 2, 3]]
   - Loop over candidates starting from the current index to avoid using the same element multiple times, and pass the next index (i + 1) to the recursive call.
   - If candidates can be reused, pass the same index (i) to the next recursive call.

"""


# -----------------------------------------------------------------------------
# 1. CORE TEMPLATE
# -----------------------------------------------------------------------------

def backtrack(path: list[Any], choices: list[Any], result: list[list[Any]]):
    """
    Generic backtracking template.

    This version is useful when each recursive step chooses one item from a set
    of remaining choices.
    """
    if not choices:
        result.append(path[:])
        return

    for i, choice in enumerate(choices):
        path.append(choice)
        remaining = choices[:i] + choices[i + 1 :]
        backtrack(path, remaining, result)
        path.pop()

    return result


def backtrack_with_pruning(
    path: list[Any],
    state: Any,
    is_valid: Callable[[list[Any], Any], bool],
    is_complete: Callable[[list[Any], Any], bool],
    candidates: Callable[[list[Any], Any], list[Any]],
    result: list[list[Any]],
):
    """
    More realistic template for interview problems.

    - path: the partial solution built so far
    - state: any extra state needed to validate or generate next moves
    - is_valid: returns whether the current path/state is still feasible
    - is_complete: returns whether the current path is a full solution
    - candidates: function that yields next possible moves
    - result: list used to collect answers
    """
    if not is_valid(path, state):
        return

    if is_complete(path, state):
        result.append(path[:])
        return

    for candidate in candidates(path, state):
        path.append(candidate)
        backtrack_with_pruning(path, state, is_valid, is_complete, candidates, result)
        path.pop()


# -----------------------------------------------------------------------------
# 2. HOW TO THINK ABOUT BACKTRACKING INTERVIEW PROBLEMS
# -----------------------------------------------------------------------------

# Use this checklist before coding:
#
# 1. What is the decision at each level?
#    Example: place a queen, choose a number, pick a subset element.
#
# 2. What defines the state?
#    Example: board positions, current index, remaining target, used elements.
#
# 3. What is the pruning condition?
#    Example: a queen attacks another queen, sum exceeds target, duplicates.
#
# 4. What is the base case?
#    Example: built a valid board, collected enough elements, reached end.
#
# 5. How do you undo a choice?
#    Example: remove queen, pop from the path, remove from used set, restore counts.
#
# 6. Do you need all answers or just one?
#    This determines whether you return a boolean or collect every solution.


# -----------------------------------------------------------------------------
# 3. LEVEL 1: SUBSETS (LC 78) AND COMBINATIONS (LC 77)
# -----------------------------------------------------------------------------

def subsets(nums: list[int]):
    """LeetCode 78: Return all subsets of a list of distinct integers.
        Example: [1, 2] -> [[], [1], [2], [1, 2]]
    """
    result = []

    def backtracking(index: int, path: list[int]):
        result.append(path[:])

        for i in range(index, len(nums)):
            path.append(nums[i])
            backtracking(i + 1, path)
            path.pop()

    backtracking(0, [])
    return result
    

## Alternative implementation using the Include/Exclude pattern
def subsets(nums: list[int]):
    """LeetCode 78: Return all subsets of a list of distinct integers.
        Example: [1, 2] -> [[], [1], [2], [1, 2]]
    """
    result = []

    def backtracking(index: int, path: list[int]):
        # Base case: if we've considered all elements
        if index == len(nums):
            result.append(path[:])
            return

        # Include the current element
        path.append(nums[index])
        backtracking(index + 1, path)
        path.pop()

        # Exclude the current element
        backtracking(index + 1, path)

    backtracking(0, [])
    return result


def combinations(n: int, k: int):
    """LeetCode 77: Return all size-k combinations from the range [1, n].
        Example: n=4, k=2 -> [[1, 2], [1, 3], [1, 4], [2, 3], [2, 4], [3, 4]]
    """
    result = []

    def backtracking(path, currNum):
        # Base case: we found a combination of size k
        if len(path) == k:
            result.append(path[:])
            return

        for i in range(currNum, n + 1):
            path.append(i)
            backtracking(path, i + 1)
            path.pop()
            
    backtracking([], 1)
    
    return result

print(subsets([1, 2, 3]))
print(combinations(4, 2))


# -----------------------------------------------------------------------------
# 4. LEVEL 2: PERMUTATIONS (LC 46) AND DUPLICATES (LC 47)
# -----------------------------------------------------------------------------

def permutations(nums: list[int]):
    """LeetCode 46: Return all permutations of a list of distinct integers."""
    result = []

    def backtracking(path, choices):
        # Base case: we've used all numbers
        if len(path) == len(nums):
            result.append(path[:])
            return  # <--- Explicit return added here

        for i, choice in enumerate(choices):
            path.append(choice)
            # Pass the remaining choices (everything except the current choice)
            backtracking(path, choices[:i] + choices[i+1:])
            path.pop()

    # nums[:] is a safe copy, though just nums works too since you slice later!
    backtracking([], nums[:])

    return result


## However, the slice creates a new list at each recursive call, which can be inefficient for large inputs. 
# A more efficient approach is to use a "used" array to track which numbers have been included in the current path.
def permutations(nums: list[int]):
    """LeetCode 46: Return all permutations of a list of distinct integers.
        Example: [1, 2, 3] -> [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]
    """
    result = []

    def backtracking(path, used):
        # Base case: we have used all the numbers
        if len(path) == len(nums):
            result.append(path[:])
            return

        for i in range(len(nums)):
            # Skip if we already used this number in the current path
            if used[i]:
                continue
            
            # 1. Choose
            used[i] = True
            path.append(nums[i])
            
            # 2. Explore
            backtracking(path, used)
            
            # 3. Un-choose (Backtrack)
            path.pop()
            used[i] = False

    # Trigger the first call with an empty path and an all-False used array
    backtracking([], [False] * len(nums))
    
    return result


def permutations_unique(nums: list[int]):
    """LeetCode 47: Return all unique permutations when nums may contain duplicates.
    Example: [1, 1, 2] -> [[1, 1, 2], [1, 2, 1], [2, 1, 1]], avoid [[1,1,2],[1,2,1],[1,1,2],[1,2,1],[2,1,1],[2,1,1]]
    """
    result = []
    
    # 1. Sort the array so duplicates are adjacent
    nums.sort()

    def backtracking(path, used):
        if len(path) == len(nums):
            result.append(path[:])
            return

        for i in range(len(nums)):
            # Skip if we already used this exact element in the current path
            if used[i]:
                continue
                
            # 2. Skip identical numbers at the same tree level
            if i > 0 and nums[i] == nums[i - 1] and not used[i - 1]:
                continue
            
            # Choose
            used[i] = True
            path.append(nums[i])
            
            # Explore
            backtracking(path, used)
            
            # Un-choose
            path.pop()
            used[i] = False

    backtracking([], [False] * len(nums))
    
    return result


print(permutations([1, 2, 3]))
print(permutations_unique([1, 1, 2]))


# -----------------------------------------------------------------------------
# 5. LEVEL 3: CONSTRAINT SEARCH / COMBINATION SUM (LC 39, 40)
# -----------------------------------------------------------------------------

def combination_sum(candidates: list[int], target: int):
    """LeetCode 39: Return all the unique combinations that sum to target. Candidates can be reused."""
    results = []

    def backtrack(start_index, current_path, current_sum):
        # Base Cases
        if current_sum == target:
            results.append(current_path[:])
            return
        if current_sum > target:
            return

        # Explore further decisions
        for i in range(start_index, len(candidates)):
            current_path.append(candidates[i])
            
            # Pass 'i' to allow reusing the same element, 
            # but prevent looking backward to avoid duplicates
            backtrack(i, current_path, current_sum + candidates[i])
            
            # Backtrack: remove the last element before the next iteration
            current_path.pop()

        backtrack(0, [], 0)
        return results


def combination_sum_no_reuse(candidates: list[int], target: int):
    """LeetCode 40: Return all unique combinations that sum to target using each number once.
    Example: [2,5,2,1,2], target=5 -> [[1,2,2],[5]].   Not valid: [[2,2,1],[2,1,2],[5],[2,1,2]].
    """
    result = []

    # 1. Sort the candidates to handle duplicate values easily
    candidates.sort()

    def backtrack(start_index, path, current_sum):
        if current_sum == target:
            result.append(path[:])
            return
        elif current_sum > target:
            return
        
        # 2. Iterate starting from start_index to prevent permutations
        for i in range(start_index, len(candidates)):
            # 3. Skip duplicates at the SAME LEVEL of the recursive tree
            if i > start_index and candidates[i] == candidates[i - 1]:
                continue
            
            path.append(candidates[i])
            
            backtrack(i + 1, path, current_sum + candidates[i])
            
            path.pop()
        
    backtrack(0, [], 0)
    return result


print(combination_sum([2, 3, 6, 7], 7))
print(combination_sum_no_reuse([10, 1, 2, 7, 6, 1, 5], 8))


# -----------------------------------------------------------------------------
# 6. LEVEL 4: BOARD SEARCH / N-QUEENS (LC 51)
# -----------------------------------------------------------------------------

def solve_n_queens(n: int):
    """LeetCode 51: Return all valid placements of n queens on an n x n board."""
    result = []
    cols = set()
    diag1 = set()  # row - col
    diag2 = set()  # row + col
    board = ["." * n for _ in range(n)]

    def dfs(row: int):
        if row == n:
            result.append(board[:])
            return

        for col in range(n):
            if col in cols or (row - col) in diag1 or (row + col) in diag2:
                continue

            cols.add(col)
            diag1.add(row - col)
            diag2.add(row + col)
            board[row] = board[row][:col] + "Q" + board[row][col + 1 :]

            dfs(row + 1)

            board[row] = board[row][:col] + "." + board[row][col + 1 :]
            cols.remove(col)
            diag1.remove(row - col)
            diag2.remove(row + col)

    dfs(0)
    return result


for solution in solve_n_queens(4):
    print(solution)


# -----------------------------------------------------------------------------
# 7. LEVEL 5: SUDOKU SOLVER (LC 37)
# -----------------------------------------------------------------------------

def solve_sudoku(board: list[list[str]]):
    """LeetCode 37: Solve a Sudoku board in-place using backtracking."""
    rows = [set() for _ in range(9)]
    cols = [set() for _ in range(9)]
    boxes = [set() for _ in range(9)]
    empties = []

    for r in range(9):
        for c in range(9):
            value = board[r][c]
            if value == ".":
                empties.append((r, c))
                continue
            rows[r].add(value)
            cols[c].add(value)
            boxes[(r // 3) * 3 + (c // 3)].add(value)

    def dfs(index: int):
        if index == len(empties):
            return True

        r, c = empties[index]
        box_index = (r // 3) * 3 + (c // 3)

        for digit in "123456789":
            if digit in rows[r] or digit in cols[c] or digit in boxes[box_index]:
                continue

            board[r][c] = digit
            rows[r].add(digit)
            cols[c].add(digit)
            boxes[box_index].add(digit)

            if dfs(index + 1):
                return True

            board[r][c] = "."
            rows[r].remove(digit)
            cols[c].remove(digit)
            boxes[box_index].remove(digit)

        return False

    dfs(0)
    return board


# -----------------------------------------------------------------------------
# 8. LEVEL 6: WORD SEARCH (LC 79)
# -----------------------------------------------------------------------------

def exist(board: list[list[str]], word: str):
    """LeetCode 79: Return True if the word can be formed by adjacent cells on the board."""
    rows = len(board)
    cols = len(board[0])

    def dfs(r: int, c: int, index: int):
        if index == len(word):
            return True

        if r < 0 or c < 0 or r >= rows or c >= cols:
            return False
        if board[r][c] != word[index]:
            return False

        temp = board[r][c]
        board[r][c] = "#"

        found = (
            dfs(r + 1, c, index + 1)
            or dfs(r - 1, c, index + 1)
            or dfs(r, c + 1, index + 1)
            or dfs(r, c - 1, index + 1)
        )

        board[r][c] = temp
        return found

    for r in range(rows):
        for c in range(cols):
            if dfs(r, c, 0):
                return True
    return False


print(exist([
    ["A", "B", "C", "E"],
    ["S", "F", "C", "S"],
    ["A", "D", "E", "E"],
], "ABCCED"))


# -----------------------------------------------------------------------------
# 9. SENIOR INTERVIEW TAKEAWAYS
# -----------------------------------------------------------------------------

"""
What senior interviewers listen for:

- Can you name the state clearly?
- Can you justify the pruning rule?
- Can you prove the complexity from the search tree?
- Can you reduce repeated work with sets, sorting, or early exits?
- Can you avoid duplicates and explain why the skip logic works?
- Can you recognize when backtracking is the wrong tool and a greedy or DP
  solution is better?

Common pitfalls:

- Forgetting to undo state changes
- Mutating a list without restoring it
- Using values when indices are needed
- Missing duplicate-handling logic
- Failing to prune impossible branches early
- Confusing "generate all" with "find one"
"""


if __name__ == "__main__":
    print("Backtracking guide loaded.")
    print("Subsets of [1, 2]:", subsets([1, 2]))
    print("Combinations of 4 choose 2:", combinations(4, 2))
    print("Permutations of [1, 2]:", permutations([1, 2]))
    print("Combination sum example:", combination_sum([2, 3, 6, 7], 7))