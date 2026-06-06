pipeline {
    agent any

    stages {

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Setup Python') {
            steps {
                sh '''
                python3 -m venv venv
                . venv/bin/activate
                pip install -r requirements.txt
                '''
            }
        }

        stage('Start Flask API') {
            steps {
                sh '''
                . venv/bin/activate
                nohup python app.py > app.log 2>&1 &
                sleep 5
                '''
            }
        }

        stage('Run Locust Test') {
            steps {
                sh '''
                . venv/bin/activate

                locust \
                -f locustfile.py \
                --host=http://localhost:5000 \
                --users 50 \
                --spawn-rate 5 \
                --run-time 30s \
                --headless
                '''
            }
        }
    }
}