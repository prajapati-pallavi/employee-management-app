pipeline {

    agent { label '' }

    stages {

        stage('Code') {

            steps {

                git url: 'https://github.com/prajapati-pallavi/employee-management-app.git'

                echo 'GitHub has been cloned successfully'
            }
        }


        stage('Build') {

            steps {

                echo 'This is Building the code'

                sh 'docker build -t employee-management-app:latest .'
            }
        }


        stage('Push to DockerHub') {

            steps {

                withCredentials([
                    usernamePassword(
                        credentialsId: 'DockerHubCred',
                        usernameVariable: 'dockerHubUser',
                        passwordVariable: 'dockerHubPass'
                    )
                ]) {

                    sh '''
                        echo "$dockerHubPass" | docker login \
                        -u "$dockerHubUser" \
                        --password-stdin
                    '''

                    sh '''
                        docker tag employee-management-app:latest \
                        $dockerHubUser/employee-management-app:latest
                    '''

                    sh '''
                        docker push \
                        $dockerHubUser/employee-management-app:latest
                    '''
                }
            }
        }


        stage('Deploy') {

            steps {

                echo 'This is Deploying the code'

                sh '''
                    docker stop employee-management-app || true
                    docker rm employee-management-app || true

                    docker run -d \
                    --name employee-management-app \
                    -p 8000:8000 \
                    employee-management-app:latest
                '''
            }
        }
    }
}
