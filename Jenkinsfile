pipeline {
    agent { label 'agent' }

    stages {

        stage('Clone') {
            steps {
                git 'https://github.com/your-repo.git'
            }
        }

        stage('Backend Setup') {
            steps {
                dir('backend') {
                    sh 'pip3 install -r requirements.txt'
                }
            }
        }

        stage('Run Backend') {
            steps {
                dir('backend') {
                    sh 'nohup python3 app.py &'
                }
            }
        }

        stage('Frontend Setup') {
            steps {
                dir('frontend') {
                    sh 'echo "Frontend ready"'
                }
            }
        }

        stage('Deploy') {
            steps {
                echo 'App deployed successfully'
            }
        }
    }
}
