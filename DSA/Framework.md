# DSA Interview Framework

## 1. Clarify and Scope
- **Restate the problem** in your own words: Summarize the core task in one sentence to confirm understanding.
- Check **data types**: Ask what the inputs and expected outputs are (e.g., integers, strings, objects).
- Ask about **constraints**: input size, value ranges, duplicates, ordering, and memory limits, modify the input array in place.
- Check for **edge cases**: Explicitly ask about empty inputs, nulls, negative numbers, or duplicates, what if no solution exists.
- Walk through **one small example** with the interviewer.

## 2. Establish Examples
- Write a **happy path example**: Create a standard, small input and write out the expected output.
- Write an **edge case example**: Create an input that tests the boundaries (e.g., an array with one element, or all identical elements).
- Confirm with the interviewer: Say, "Given this input, the expected output is X, correct?" -- Keep them visible in the code comments for testing later.
- State the function signature and return type.
- Explain any assumptions you are making.

## 3. Brainstorm and Trade-offs
- Start with the simplest **naive solution** (brute force) and its O(N) time and space complexity.
- Identify the **bottleneck**: Point out why the brute force is slow (e.g., "We are repeatedly searching the same array, which takes O(N) time per lookup").
- Propose **optimizations**: Suggest data structures or algorithms to fix the bottleneck (e.g., using a Hash Set for O(1) lookups).
- State **trade-offs**: Compare your proposed solution to the brute force (e.g., "We trade O(N) space to bring the time complexity down to O(N)").
- **Get the green light**: Ask, "Are you comfortable with this approach, or would you like me to optimize further before I code?"

## 4. Execute and Communicate
- Start with the **comment skeleton**: Outline the logic blocks in comments before writing code.
- Write **guard clauses**: Handle the edge cases (like empty inputs) at the very top of your function.
- **Talk while typing**: Explain your thought process line-by-line as you code.
- Use domain-specific **variables**: Write ⁠max_profit⁠ or ⁠left_pointer⁠, not ⁠x⁠ or ⁠i⁠ (unless ⁠i⁠ is a standard loop counter).
- **Abstract complex logic**: Keep the code modular and easy to review. If a block of code does a specific sub-task, move it to a cleanly named helper function.
- **Pace yourself**: Stop periodically to ensure the interviewer is following along.

## 5. Test and Dry Run
- Do not declare you are finished: When the code is done, say, "Let me trace through this with our example to make sure it works."
- Trace line-by-line: Walk through your code using the "happy path" example from Stage 2.
- Track variables: Write down the changing values of your variables in the comments as the loop progresses.
- Verify boundaries: Double-check loop conditions (e.g., ⁠<⁠ vs ⁠<=⁠) to ensure there are no off-by-one errors.
- Fix bugs silently or narrate the fix: If you catch a bug, say, "Ah, I see an issue here for the base case, let me correct that," and fix it.

## 6. Final Complexity Wrap-Up
- State final **Time Complexity**: Give the Big-O notation and one sentence justifying it.
- State final **Space Complexity**: Give the Big-O notation, explicitly mentioning if it includes the recursive call stack or just auxiliary structures.

## Compact interview script
1. **Clarify:** “Let me restate the problem and confirm a few constraints.”
2. **Example:** “Let’s verify the expected behavior with a small input.”
3. **Baseline:** “The simplest correct approach is ..., with `O(...)` time and `O(...)` space.”
4. **Optimize:** “The bottleneck is ..., so I can improve it using ...”
5. **Plan:** “I’ll first ..., then ..., while maintaining ...”
6. **Code:** Implement while explaining intent and checking assumptions.
7. **Test:** Dry-run normal, edge, and failure cases.
8. **Conclude:** Restate correctness, complexity, and the main trade-off.