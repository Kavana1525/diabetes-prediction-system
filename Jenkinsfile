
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
