# 🔄 Phase 4: Jenkins & CI/CD Automation

Welcome to Phase 4! Learn to automate test execution with Jenkins and build professional CI/CD pipelines.

## 📚 What You'll Learn (Weeks 7-8)

### Week 7: Jenkins Fundamentals
- **Jenkins Installation:** Setup on Windows
- **Jenkins UI:** Dashboard navigation
- **Jobs/Projects:** Creating and configuring
- **Build Triggers:** Manual, scheduled, SCM
- **Build Steps:** Running scripts and commands
- **Post-Build Actions:** Notifications, reports
- **Plugins:** Installing and configuring
- **User Management:** Roles and permissions

### Week 8: CI/CD Pipeline Development
- **Pipeline as Code:** Jenkinsfile
- **Declarative Pipeline:** Modern syntax
- **Scripted Pipeline:** Advanced control
- **Git Integration:** Trigger builds on commits
- **Parallel Execution:** Run tests concurrently
- **Test Reports:** Publishing HTML reports
- **Email Notifications:** Build status alerts
- **Scheduled Builds:** Cron-based execution

## 🗂️ Folder Structure

```
phase4-jenkins-cicd/
├── README.md (You are here!)
├── jenkins-setup/
│   ├── installation_guide.md
│   ├── initial_config.md
│   ├── plugins_list.md
│   └── screenshots/
├── pipeline-basics/
│   ├── Jenkinsfile.simple
│   ├── Jenkinsfile.selenium
│   ├── Jenkinsfile.robot
│   ├── Jenkinsfile.parallel
│   └── README.md
├── project-ci-pipeline/
│   ├── Jenkinsfile
│   ├── tests/
│   ├── config/
│   ├── scripts/
│   └── README.md
└── resources/
    ├── jenkins_cheatsheet.md
    └── troubleshooting.md
```

## 🎯 Learning Path

### Week 7 Tasks:
1. **Day 1:** Install Jenkins and Java
2. **Day 2:** Configure Jenkins, install plugins
3. **Day 3:** Create first freestyle job
4. **Day 4:** Schedule automated test execution
5. **Day 5:** Configure email notifications
6. **Day 6-7:** Practice and troubleshooting

### Week 8 Tasks:
1. **Day 1-2:** Learn Pipeline syntax
2. **Day 3:** Create Pipeline for Selenium tests
3. **Day 4:** Create Pipeline for Robot tests
4. **Day 5:** Git integration
5. **Day 6:** Parallel test execution
6. **Day 7:** Complete CI/CD pipeline

## 🏆 Project: Complete CI/CD Pipeline

Build a production-ready Jenkins pipeline:
- Automatic test execution on code commit
- Parallel test execution
- Test report publishing
- Email notifications on failure
- Scheduled regression runs
- Multi-browser testing
- Professional Jenkins configuration

## ✅ Success Criteria

By the end of Phase 4, you should be able to:

- [ ] Install and configure Jenkins
- [ ] Create and manage Jenkins jobs
- [ ] Write Jenkinsfile pipelines
- [ ] Integrate Jenkins with Git
- [ ] Schedule automated test runs
- [ ] Configure email notifications
- [ ] Publish test reports
- [ ] Run tests in parallel
- [ ] Troubleshoot Jenkins issues
- [ ] Build complete CI/CD workflows

## 💡 Key Concepts

### Freestyle Job vs Pipeline
- **Freestyle:** GUI-based, simple, limited
- **Pipeline:** Code-based, version controlled, powerful
- **Best Practice:** Use Pipeline for everything

### Jenkinsfile Example

```groovy
pipeline {
    agent any
    
    stages {
        stage('Setup') {
            steps {
                echo 'Setting up test environment...'
                bat 'python -m venv venv'
                bat 'venv\\Scripts\\activate && pip install -r requirements.txt'
            }
        }
        
        stage('Run Selenium Tests') {
            steps {
                echo 'Running Selenium tests...'
                bat 'venv\\Scripts\\activate && pytest tests/ --html=report.html'
            }
        }
        
        stage('Run Robot Tests') {
            steps {
                echo 'Running Robot Framework tests...'
                bat 'venv\\Scripts\\activate && robot --outputdir results tests/'
            }
        }
        
        stage('Publish Reports') {
            steps {
                publishHTML([
                    reportDir: 'results',
                    reportFiles: 'report.html',
                    reportName: 'Test Report'
                ])
            }
        }
    }
    
    post {
        always {
            echo 'Cleaning up...'
            cleanWs()
        }
        success {
            echo 'Tests passed! ✅'
            emailext body: 'All tests passed!', 
                     subject: 'Build Success', 
                     to: 'qa@example.com'
        }
        failure {
            echo 'Tests failed! ❌'
            emailext body: 'Some tests failed. Check Jenkins.', 
                     subject: 'Build Failed', 
                     to: 'qa@example.com'
        }
    }
}
```

## 🛠️ Required Tools

### Installation Order:
1. **Java JDK 11+** (Required for Jenkins)
2. **Jenkins LTS** (Long Term Support version)
3. **Git** (Already installed in Phase 1)

### Essential Jenkins Plugins:
- **Pipeline:** Pipeline functionality
- **Git Plugin:** Git integration
- **HTML Publisher:** Publish HTML reports
- **Email Extension:** Advanced email notifications
- **Green Balls:** Change build icons to green
- **Blue Ocean:** Modern UI (optional)

## 📖 Jenkins Commands

```powershell
# Start Jenkins (after installation)
# Service runs automatically, access at:
http://localhost:8080

# Stop Jenkins service
net stop jenkins

# Start Jenkins service
net start jenkins

# Restart Jenkins service
net stop jenkins && net start jenkins
```

## 🎓 Best Practices

### Pipeline Best Practices:
✅ **Version Control:** Store Jenkinsfile in Git
✅ **Parameterize:** Make pipelines configurable
✅ **Modular:** Break into stages
✅ **Error Handling:** Use try-catch
✅ **Clean Up:** Always clean workspace
✅ **Notifications:** Alert on failures
✅ **Parallel:** Run independent tests concurrently

### Security:
✅ **Strong Passwords:** Use secure credentials
✅ **Role-Based Access:** Limit permissions
✅ **API Tokens:** For automation
✅ **Credentials Plugin:** Store secrets safely

## 🚀 Getting Started

```powershell
# Navigate to jenkins-setup
cd phase4-jenkins-cicd\jenkins-setup

# Follow installation guide
start installation_guide.md
```

## 📊 Build Triggers

### Types of Triggers:
1. **Manual:** Click "Build Now"
2. **SCM Polling:** Check Git for changes
3. **Webhooks:** Git notifies Jenkins
4. **Scheduled:** Cron-based (e.g., nightly builds)
5. **Upstream:** Trigger after another job

### Cron Syntax Examples:
```
H 2 * * *          # Daily at 2 AM
H * * * *          # Every hour
H H * * 1-5        # Weekdays
H 0,12 * * *       # Twice daily (midnight and noon)
```

## 🎯 Common Use Cases

### 1. Smoke Tests (After Every Commit)
```groovy
triggers {
    pollSCM('H/5 * * * *')  // Check every 5 minutes
}
```

### 2. Regression Tests (Nightly)
```groovy
triggers {
    cron('H 2 * * *')  // Every night at 2 AM
}
```

### 3. Full Suite (Weekly)
```groovy
triggers {
    cron('H 2 * * 0')  // Every Sunday at 2 AM
}
```

## 🐛 Troubleshooting

### Common Issues:
1. **Jenkins won't start:** Check Java installation
2. **Job fails:** Check console output
3. **Tests don't run:** Verify paths and commands
4. **Reports not showing:** Check HTML Publisher plugin
5. **Email not sent:** Configure SMTP settings

## 🎯 What's Next?

After Phase 4:
- ✅ You'll have industrial CI/CD experience
- ✅ You'll automate test execution professionally
- ✅ You'll be ready for advanced topics (Phase 5)
- ✅ You'll have Jenkins on your resume!

**Ready to automate everything?** Start with `jenkins-setup/installation_guide.md`! 🔄
