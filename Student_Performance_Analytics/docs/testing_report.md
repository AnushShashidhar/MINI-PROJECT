# Brief Testing Report

**Project:** PS2 – AI-Powered Student Performance Analytics  
**Test command:** `python -m unittest discover -s tests -v`  
**Execution date:** 30 November 2026

## Summary

| Item | Result |
|---|---:|
| Automated test cases | 2 |
| Passed | 2 |
| Failed | 0 |
| Overall | PASS |

## Test cases

| Test | Purpose | Expected result | Actual result |
|---|---|---|---|
| `test_statistics_and_screening` | Checks that the statistics function counts three sample students and that the screening rule classifies the sample rows as High, Lower, and High. | Student count is 3; risk labels match expected values. | Passed |
| `test_loader_rejects_invalid_gpa` | Supplies a temporary CSV containing GPA 4.5, outside the dataset's accepted 0–4 range. | The data loader raises `ValueError`. | Passed |

## Execution output

```text
Ran 2 tests
OK
```

## Scope and limitations

These are basic unit tests for the analysis and data-validation functions. They do not constitute full system, user-acceptance, performance, or Gemini API integration testing. The Gemini stage requires a valid API key and network access, so it is not covered by this automated test run. A separate clean-clone run should be performed on a second computer before final submission.
