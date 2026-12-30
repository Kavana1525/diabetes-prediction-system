# Chapter 7: GitHub Repository and Version Control

## 7.1 Repository

The source code, tests, documents and screenshots of the project are kept in one GitHub repository:
https://github.com/Kavana1525/diabetes-prediction-system

| Folder or file | Contents |
|---|---|
| `app/` | Streamlit web application |
| `src/` | Data preparation, model training, prediction, database and report code |
| `tests/` | Automated tests |
| `data/`, `models/`, `notebooks/` | Dataset, saved model and analysis |
| `docs/`, `screenshots/` | Report chapters and images |
| `Jenkinsfile` | Build and test pipeline |

## 7.2 Branching Strategy

The `main` branch holds the combined, reviewed work. Each member worked on a separate branch and did not push directly to `main`. Branch names show the purpose of the work:

- `feature/` for new features, such as `feature/streamlit-app` and `feature/sqlite-history`
- `fix/` for corrections, such as `fix/patient-id`
- `docs/` for documentation, such as `docs/report-chapters`
- `ci/` and `conflict/` for pipeline fixes and merge conflict work

## 7.3 Issues and Pull Requests

Tasks were written as GitHub Issues and assigned to members. When a task was ready, its branch was pushed and a Pull Request was opened. The changes were reviewed before being merged into `main`. For example, Issue #7 covered the health form and risk result.

## 7.4 Commits

Members made small commits with messages that describe the change, for example "Add patient registration with automatic ID". This makes it easy to see who changed what, and when.

## 7.5 Merge Conflicts

A merge conflict happens when two branches change the same lines of a file. In this project, two branches (`conflict/kavana` and `conflict/brunda`) changed `requirements.txt`. The conflict was resolved by editing the file, committing the result and merging it through a Pull Request.

## 7.6 Ignored Files

The `.gitignore` file keeps local and temporary files out of the repository, such as the patient history database, virtual environments and Python cache files.
