pipeline {
    // Change the label to match a Linux agent in your Jenkins installation.
    agent { label 'linux' }

    options {
        skipDefaultCheckout()
        disableConcurrentBuilds()
        timeout(time: 10, unit: 'MINUTES')
    }

    // Run the tests every evening at 22:30 Berlin time.
    triggers {
        cron('TZ=Europe/Berlin\n30 22 * * *')
    }

    stages {
        stage('Checkout') {
            steps {
                deleteDir()
                checkout scm
            }
        }
        stage('Install') {
            steps {
                sh '''
                    python3 -m venv .venv
                    .venv/bin/python -m pip install -r requirements.txt
                '''
            }
        }
        stage('Test') {
            steps {
                sh 'PYTHON_BIN=.venv/bin/python bash scripts/run_ci.sh'
            }
        }
    }

    post {
        always {
            archiveArtifacts artifacts: 'reports/*.xml', allowEmptyArchive: true
            junit testResults: 'reports/junit.xml', allowEmptyResults: true
        }
    }
}
