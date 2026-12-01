# Lab 5: Static Code Analysis — Issues Report

## Tools used

- **Pylint:** checks Python code quality, documentation, naming, and potentially problematic code patterns.
- **Bandit:** checks Python source code for common security weaknesses.
- **Flake8:** checks Python style and formatting, including PEP 8 rules.

## Issues identified in the original program

The line numbers below refer to the original starter `blood_donation.py`; they may differ from the final file.

| Issue | Type / severity | Original line(s) | Description | Fix approach |
|---|---|---:|---|---|
| Shell command execution with `os.system()` | Security — High | 65 | Phone numbers were concatenated into a shell command, creating a possible command-injection risk. | Replaced it with `subprocess.run()` and a list of arguments without invoking a shell. |
| Insecure temporary file creation | Security — Medium | 60 | `tempfile.mktemp()` generated a filename without securely creating the file, creating a possible race condition. | Replaced it with `tempfile.NamedTemporaryFile()` using `delete=False`. |
| Hardcoded password | Security — Low (Bandit B105) | 5 | A password was stored directly in the source code and was not used by the demonstration. | Removed the unused hardcoded password. |
| Mutable default argument | Code quality / correctness | 17 | `notes=[]` could be shared across calls to the registration function. | Changed the default to `None` and initialized a new list inside the function. |
| Assertion used for input validation | Security / correctness — Low (Bandit B101) | 18 | `assert` can be disabled when Python runs with optimization, so it should not be used for normal input validation. | Replaced it with an explicit blood-group check that raises `ValueError`. |
| Broad exception handling | Code quality | 45 | `except Exception` could hide unrelated programming errors. | Replaced broad exception handling with an explicit check for an unsupported patient blood group, returning zero. |
| Function and parameter naming | Style / maintainability | Multiple | CamelCase names did not follow the conventional Python `snake_case` naming style. | Renamed functions and parameters to `snake_case` and updated their call sites. |
| Missing whitespace around assignment | Style — Low | 81 | The eligible-donor assignment did not follow PEP 8 spacing conventions. | Added spaces around the assignment operator. |

## Other improvements in the final program

In addition to the issues above, the final version:

- Defines compatibility for all eight blood groups.
- Separates universal red-cell donor (`O-`) and universal red-cell recipient (`AB+`) checks into clearly named functions.
- Rejects non-positive donation units and negative low-stock thresholds.
- Adds module, function, and helper documentation.
- Handles the optional SMS utility not being installed by catching `FileNotFoundError`.

## Final analysis results

The supplied final reports show:

| Tool | Final result |
|---|---|
| Pylint | **10.00/10** |
| Flake8 | **No output; zero style violations reported** |
| Bandit | **0 High, 0 Medium, 3 Low findings** |

### Remaining Bandit findings

The final Bandit report contains these three low-severity warnings:

- **B404:** importing the `subprocess` module may have security implications.
- **B607:** the command `send-sms` is called using a partial executable path.
- **B603:** Bandit flags the `subprocess.run()` call for review.

The final code passes arguments as a list and does not enable `shell=True`. The warnings are documented rather than suppressed. The SMS helper still depends on the external `send-sms` utility being installed and configured.

## Summary

The final code addresses the unsafe shell command, insecure temporary-file creation, hardcoded password, mutable default argument, assertion-based validation, broad exception handling, naming issues, and formatting issue found in the starter program. The submitted reports show a Pylint score of 10.00/10, no Flake8 findings, and three remaining low-severity Bandit warnings.
