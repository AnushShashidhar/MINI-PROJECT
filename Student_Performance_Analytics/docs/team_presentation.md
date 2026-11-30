# Three-Person Team Presentation Plan

Suggested total presentation time: 6–9 minutes. Replace the role labels with the actual team members' names.

## Presenter 1 – Problem, dataset, and mathematical formulation

**Slides / topics:**
- Project title and problem statement.
- Why student performance data is analysed.
- Dataset fields: weekly study time, absences, and GPA.
- Descriptive statistics and Pearson correlation.
- Regression equation and train/test split.

**Demonstrate:** Show the dataset columns and explain the mathematical formulation in simple terms.

## Presenter 2 – Software design, modules, and application demo

**Slides / topics:**
- Overall workflow: CSV → validation → analysis → charts → optional Gemini explanation → report files.
- Explain the six modules and the role of `app.py`.
- Show the three Matplotlib charts.
- Explain that Gemini is optional and returns ordinary plain text.

**Demonstrate:** Run `python app.py --skip-ai` and show the generated files in `output/`.

## Presenter 3 – Testing, results, GitHub, and conclusion

**Slides / topics:**
- Explain the experimental screening categories and their limitations.
- Present the two automated tests: 2 passed, 0 failed.
- Show the testing report and project README.
- Explain GitHub publishing and how a new user runs the project from a clean clone.
- Summarise limitations and possible future improvements.

**Demonstrate:** Run `python -m unittest discover -s tests -v` and show the GitHub repository. If a clean clone has been tested, show the commands used and the generated outputs.

## Suggested handover

1. Presenter 1 explains what problem is being solved and the mathematics behind it.
2. Presenter 2 explains how the software implements the solution and demonstrates the application.
3. Presenter 3 proves that the project is tested, reproducible, and ready to share.

## Before presenting

- Add all three names and student details to the title/contribution slide.
- Capture real screenshots from the final running application.
- Replace the example GitHub URL in the README with the team's actual repository URL.
- Do not claim that a clean-clone test or Gemini API test passed unless the team has actually performed it.
