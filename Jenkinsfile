pipeline {
    agent any

    stages {

        stage('Build Docker Image') {
            steps {
                bat 'docker build -t devops-project .'
            }
        }

        stage('Run Container') {
            steps {
                bat 'docker run -d -p 9090:5000 --name devops-container devops-project'
            }
        }
    }
}