### 1. Which issues were the easiest to fix, and which were the hardest? Why?
The easiest issues to fix were things like unused imports, missing blank lines, and naming convention errors. These were mostly formatting or cleanup changes that didn’t affect how the program ran.
The harder ones were fixing the bare except and removing eval(). These required rethinking the code logic — for example, adding proper exception handling and using ast.literal_eval() instead of eval() for safety. Converting the global variable into a class-based structure also took a bit of effort because it changed how functions interacted with shared data.


### 2. Did the static analysis tools report any false positives? If so, describe one example.
Yes, there was at least one mild false positive. Pylint complained about the use of the global variable and “too few blank lines,” which technically followed the rules but didn’t cause any real runtime issue. These are stylistic rather than functional problems — they improve readability but don’t necessarily indicate an actual bug.

### 3. How would you integrate static analysis tools into your actual software development workflow?
I’d integrate these tools as part of both local development and continuous integration (CI). For local use, I’d set up a pre-commit hook so that Flake8, Bandit, and Pylint run automatically before code is committed. In a CI pipeline (like GitHub Actions or GitLab CI), I’d add these tools as separate stages — the build would fail if severe issues are detected. This way, code stays consistent and secure across the team without relying only on manual reviews.

### 4. What tangible improvements did you observe in the code quality, readability, or potential robustness after applying the fixes?
After applying the fixes, the code became much cleaner and more reliable. The logic is easier to follow now that functions have proper docstrings and consistent naming. Using context managers for file operations made the code safer, and adding input validation prevented crashes from invalid inputs. Overall, the program feels more structured and professional, with fewer silent errors and clearer flow.