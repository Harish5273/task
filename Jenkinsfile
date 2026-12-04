pipeline {
    agent any

    triggers {
        pollSCM('H/2 * * * *')
    }

    options {
        disableConcurrentBuilds()
        timestamps()
    }

    stages {

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Validate Code') {
            steps {
                sh '''
                    python3 -m compileall -q app.py
                    echo "Python syntax validation successful"
                '''
            }
        }

        stage('Build Docker Image') {
            steps {
                sh '''
                    docker compose build
                '''
            }
        }

        stage('Deploy Application') {
            steps {
                sh '''
                    docker compose up -d --remove-orphans
                '''
            }
        }

        stage('Verify Application') {
            steps {
                sh '''
                    echo "Waiting for application..."

                    for i in $(seq 1 30); do
                        if curl -fsS http://localhost:5000/health; then
                            echo "Application is healthy"
                            exit 0
                        fi
                        sleep 5
                    done

                    echo "Application health check failed"
                    docker compose logs
                    exit 1
                '''
            }
        }
    }

    post {
        success {
            echo 'CI/CD completed successfully!'
        }

        failure {
            echo 'CI/CD pipeline failed. Check Jenkins console output.'
        }
    }
}
