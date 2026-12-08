pipeline {
    agent any

    options {
        disableConcurrentBuilds()
    }

    stages {

        stage('Checkout') {
            steps {
                checkout scm
                echo 'Code checked out from GitHub'
            }
        }

        stage('Build') {
            steps {
                sh '''
                    python3 -m venv venv
                    . venv/bin/activate
                    pip install -r requirements.txt
                '''
            }
        }

        stage('Test') {
            steps {
                sh '''
                    . venv/bin/activate
                    pytest
                '''
            }
        }

        stage('Deploy') {
            steps {
                sh '''
                    PIDFILE=/tmp/jenkins-scm-one-tier.pid

                    if [ -f "$PIDFILE" ]; then
                        OLD_PID=$(cat "$PIDFILE")
                        if kill -0 "$OLD_PID" 2>/dev/null; then
                            kill "$OLD_PID"
                            sleep 2
                        fi
                    fi

                    nohup "$WORKSPACE/venv/bin/python" \
                        "$WORKSPACE/app.py" \
                        > "$WORKSPACE/app.log" 2>&1 \
                        < /dev/null &

                    echo $! > "$PIDFILE"
                    sleep 3

                    python3 -c "import urllib.request; print(urllib.request.urlopen('http://127.0.0.1:5000').read().decode())"
                '''
            }
        }
    }
}
