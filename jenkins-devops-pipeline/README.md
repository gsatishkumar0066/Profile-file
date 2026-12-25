# Jenkins pipeline

An alternative implementation of checkout → unit tests → Docker build → Trivy security gate. Configure an isolated Jenkins agent with Python 3, Docker and Trivy installed. The local Docker daemon grants substantial privileges; use isolated, disposable workers rather than a shared production host.

Point a Multibranch Pipeline at `jenkins-devops-pipeline/Jenkinsfile`. Registry publishing is deliberately omitted until an authorized registry and scoped Jenkins credentials are selected. A SonarQube stage can be added before build after configuring the approved Sonar server, scanner and quality gate webhook; do not embed its token in this repository.
