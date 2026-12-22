pipeline {
    agent any
    stages {
        stage('Test') { steps { sh 'python3 -m unittest -v' } }
        stage('Run ETL') { steps { sh 'python3 etl.py' } }
    }
    post { failure { echo 'Pipeline failed: raise an incident ticket' } }
}
