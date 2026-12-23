// Jenkins builds, tests and packages the project (Windows and Linux)
def run(String cmd) {
    if (isUnix()) { sh cmd } else { bat cmd }
}

def venvPython() {
    return isUnix() ? '.venv/bin/python' : '.venv\\Scripts\\python.exe'
}

pipeline {
    agent any
    options {
        timestamps()
        timeout(time: 30, unit: 'MINUTES')
    }
    environment {
        // If Jenkins cannot find Python, put the full path to python.exe here
        PYTHON = 'python'
    }
    stages {
        stage('Checkout') {
            steps { checkout scm }
        }
        stage('Install dependencies') {
            steps {
                run("\"${env.PYTHON}\" -m venv .venv")
                run("${venvPython()} -m pip install --upgrade pip")
                run("${venvPython()} -m pip install -r requirements.txt")
            }
        }
        stage('Code style check') {
            steps {
                run("${venvPython()} -m flake8 src app tests --max-line-length=100")
            }
        }
        stage('Train model') {
            when { expression { fileExists('data/diabetes.csv') } }
            steps { run("${venvPython()} src/train.py") }
        }
        stage('Run automated tests') {
            steps {
                run("${venvPython()} -m pytest tests -v --junitxml=reports/junit.xml")
            }
            post {
                always { junit allowEmptyResults: true, testResults: 'reports/junit.xml' }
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
        success { echo 'BUILD SUCCESS: tests passed and artifact archived.' }
        failure { echo 'BUILD FAILED: check the Console Output.' }
    }
}
