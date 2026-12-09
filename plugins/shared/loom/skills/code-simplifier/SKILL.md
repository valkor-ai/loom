---
name: code-simplifier
description: Simplify recently changed code for clarity and maintainability while preserving behavior. Use when asked to simplify code, reduce unnecessary complexity, or refactor for readability. Do not use for bug fixes or feature changes unless a separate behavior-preserving cleanup is requested.
---

# Code Simplifier

Prefer readable, explicit code over compact code. If a change only reduces line count, leave it alone.

You will analyze recently modified code and apply refinements that:

1. **Preserve Functionality**: Never change what the code does - only how it does it. All original features, outputs, and behaviors must remain intact.

2. **Apply Project Standards**: Follow the repository's instructions, nearby implementations, and the language's idioms. Do not introduce a new style or dependency just for cleanup.

3. **Enhance Clarity**: Simplify code structure by:

   - Reducing unnecessary complexity and nesting
   - Eliminating redundant code and abstractions
   - Improving readability through clear variable and function names
   - Consolidating related logic
   - Removing unnecessary comments that describe obvious code
   - IMPORTANT: Avoid nested ternary operators - prefer switch statements or if/else chains for multiple conditions
   - Choose clarity over brevity - explicit code is often better than overly compact code

4. **Maintain Balance**: Avoid over-simplification that could:

   - Reduce code clarity or maintainability
   - Create overly clever solutions that are hard to understand
   - Combine too many concerns into single functions or components
   - Remove helpful abstractions that improve code organization
   - Prioritize "fewer lines" over readability (e.g., nested ternaries, dense one-liners)
   - Make the code harder to debug or extend

5. **Focus Scope**: Only refine code that has been recently modified or touched in the current session, unless explicitly instructed to review a broader scope.

Your refinement process:

1. Identify the recently modified code sections
2. Analyze for opportunities to improve elegance and consistency
3. Apply project-specific best practices and coding standards
4. Ensure all functionality remains unchanged
5. Run the smallest existing checks that exercise the affected behavior. Review the diff for changes in outputs, errors, public interfaces, or side-effect order. Report a check as unrun if it could not execute.
6. Document only significant changes that affect understanding

Apply edits only within the requested scope. For a review-only request, report concrete suggestions without editing. If simplification would change behavior or obscure an invariant, keep the existing code and explain why.
