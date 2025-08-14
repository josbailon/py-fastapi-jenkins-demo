// Jenkins Declarative Pipeline para FastAPI + PyTest + Docker
pipeline {
  agent none

  options {
    timestamps()
    ansiColor('xterm')
  }

  stages {
    stage('Checkout') {
      agent any
      steps {
        checkout scm
        sh 'python --version || true'
      }
    }

    stage('Test (Python 3.12 en Docker)') {
      agent {
        docker {
          image 'python:3.12-slim'
          args '-u' // modo unbuffered para logs en tiempo real
        }
      }
      steps {
        sh '''
          python --version
          pip install --no-cache-dir -r requirements.txt
          mkdir -p reports
          pytest -q --junitxml=reports/junit.xml
        '''
      }
      post {
        always {
          junit 'reports/junit.xml'
          archiveArtifacts artifacts: 'reports/**', fingerprint: true
        }
      }
    }

    stage('Build Docker image') {
      agent any
      environment {
        IMAGE_NAME = "fastapi-demo:${env.BUILD_NUMBER}"
      }
      steps {
        sh '''
          docker --version
          docker build -t $IMAGE_NAME .
        '''
      }
    }
  }
}
