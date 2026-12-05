# Definition of Done (DoD)

A user story is considered **Done** only when all of the following criteria are met:
1. Code is clean, well-structured, and passes `flake8` linting with zero errors.
2. Core business logic and rules have passing unit tests (`pytest`) and/or Gherkin BDD scenarios (`behave`).
3. Changes are submitted via a Pull Request with peer review and pass the GitHub Actions CI pipeline.
4. UI displays clear feedback and error messages without console or runtime errors.
5. Product Owner accepts the story during Sprint Review.
