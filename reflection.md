# Lab 5: Static Code Analysis — Reflection

## 1. What is static code analysis, and why is it useful?

Static code analysis is the process of examining source code without running the program. It helps identify possible programming mistakes, security weaknesses, and style or maintainability problems. Finding these issues early makes code easier to maintain and can reduce the risk of defects reaching users.

## 2. What are the differences between Pylint, Bandit, and Flake8?

Pylint checks overall Python code quality. It reports issues such as missing documentation, naming problems, and code patterns that may indicate mistakes. Bandit focuses on security and identifies potentially unsafe operations and coding patterns. Flake8 checks code style and formatting, including PEP 8 violations. Using all three tools provides different but complementary views of the same program.

## 3. What issues were found in the blood donation program, and how were they addressed?

The starter program contained a hardcoded password, a mutable default list argument, assertion-based input validation, broad exception handling, insecure temporary-file creation, and shell command execution through `os.system()`. It also had naming and formatting issues. The code was updated to remove the unused password, use `None` as the default for the notes argument and create a new list inside the function, validate blood groups explicitly, avoid broad exception handling, use `NamedTemporaryFile()`, and call `subprocess.run()` with a list of arguments instead of building a shell command. Function names and formatting were also improved. The final version additionally defines compatibility for all eight blood groups and validates donation units and stock thresholds.

## 4. What did the final analysis reports show, and what are the limitations of static analysis?

The supplied final Pylint report gave the program a score of **10.00/10**. The final Flake8 report was empty, meaning it reported no style violations. Bandit reported **three Low-severity findings**: B404 for importing `subprocess`, B607 for using a partial executable path, and B603 for the subprocess call. There were no Medium- or High-severity findings in the final Bandit report.

Static analysis is useful because it can identify common problems consistently, but it cannot prove that a program is completely correct or secure. Some findings need human review, and tools can produce warnings that require context. Static analysis should therefore be used together with running the program, testing its behaviour, and reviewing the code.
