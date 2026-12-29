# Chapter 8: CI/CD Pipeline Implementation

## 8.1 Overview
We use Jenkins for Continuous Integration. It runs on a Windows laptop as a
Multibranch Pipeline. It checks GitHub every 2 minutes. When a branch changes,
Jenkins builds and tests it automatically.

## 8.2 Pipeline Stages
| Stage | What it does |
|---|---|
| Checkout | Gets the latest code from GitHub |
| Install dependencies | Creates a virtual environment and installs `requirements.txt` |
| Code style check | Runs Flake8 with a 100 character line limit |
| Train model | Runs `src/train.py` when `data/diabetes.csv` exists |
| Run automated tests | Runs Pytest and publishes a JUnit report |
| Package build | Zips `src`, `app`, `models` and `requirements.txt` into `build.zip` |

If a stage fails, the later stages are skipped and the build is marked failed.

## 8.3 Build Artifact
Jenkins archives `build.zip` for each successful build. It can be downloaded
from the build page.

## 8.4 Problems Faced and Solutions
| Problem | Solution |
|---|---|
| Jenkinsfile errors on some branches | Corrected the pipeline and updated branches from `main` |
| Jenkins could not find Python | Gave the full path to `python.exe` |
| Disk became full during builds | Deleted old `.venv` folders in the Jenkins workspace |

## 8.5 Merge Conflict Activity
Two branches changed the `pytest` line in `requirements.txt`. The second Pull
Request showed a conflict. It was resolved and merged through PR #24.

## 8.6 Jenkinsfile
```groovy

pipeline {
    agent any

    options {
        timestamps()
        timeout(time: 30, unit: 'MINUTES')
    }

    stages {

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Install dependencies') {
            steps {
                script {
                    if (isUnix()) {
                        sh 'python3 -m venv .venv'
                        sh '.venv/bin/python -m pip install --upgrade pip'
                        sh '.venv/bin/python -m pip install -r requirements.txt'
                    } else {
                        bat '"C:\\Users\\brund\\AppData\\Local\\Programs\\Python\\Python312\\python.exe" -m venv .venv'
                        bat '.venv\\Scripts\\python.exe -m pip install --upgrade pip'
                        bat '.venv\\Scripts\\python.exe -m pip install -r requirements.txt'
                    }
                }
            }
        }

        stage('Code style check') {
            steps {
                script {
                    if (isUnix()) {
                        sh '.venv/bin/python -m flake8 src app tests --max-line-length=100'
                    } else {
                        bat '.venv\\Scripts\\python.exe -m flake8 src app tests --max-line-length=100'
                    }
                }
            }
        }

        stage('Train model') {
            when {
                expression {
                    fileExists('data/diabetes.csv')
                }
            }
            steps {
                script {
                    if (isUnix()) {
                        sh '.venv/bin/python src/train.py'
                    } else {
                        bat '.venv\\Scripts\\python.exe src/train.py'
                    }
                }
            }
        }

        stage('Run automated tests') {
            steps {
                script {
                    if (isUnix()) {
                        sh 'mkdir -p reports'
                        sh '.venv/bin/python -m pytest tests -v --junitxml=reports/junit.xml'
                    } else {
                        bat 'if not exist reports mkdir reports'
                        bat '.venv\\Scripts\\python.exe -m pytest tests -v --junitxml=reports/junit.xml'
                    }
                }
            }
            post {
                always {
                    junit allowEmptyResults: true, testResults: 'reports/junit.xml'
                }
            }
        }

        stage('Package build') {
            steps {
                script {
                    if (isUnix()) {
                        sh 'zip -r build.zip src app models requirements.txt'
                    } else {
                        bat 'powershell -NoProfile -Command "Compress-Archive -Path src,app,models,requirements.txt -DestinationPath build.zip -Force"'
                    }
                }

                archiveArtifacts artifacts: 'build.zip', fingerprint: true
            }
        }
    }

    post {
        success {
            echo 'BUILD SUCCESS: tests passed and artifact archived.'
        }
        failure {
            echo 'BUILD FAILED: check the Console Output.'
        }
    }
}

```
