# AutoDeploy: CI/CD Pipeline for a Python Web App

Push to `main` -> tests run -> Docker image builds -> app deploys to AWS EC2 -> health check.

## 1. Run on your computer (Windows cmd)
Needs Python 3.12 or newer. Run inside the project folder:

    python -m venv venv
    venv\Scripts\activate
    pip install -r requirements-dev.txt
    pytest -v
    python app.py

Open http://127.0.0.1:5000 (Ctrl+C stops it).

## 2. Push to GitHub
Create an empty repository named `autodeploy` on GitHub (no README), then:

    git init
    git add .
    git commit -m "Initial commit"
    git branch -M main
    git remote add origin https://github.com/VaishnaviPimparwar/autodeploy.git
    git push -u origin main

Open the **Actions** tab: the `test` job should turn green. `deploy` is skipped for now.

## 3. Create the EC2 server
1. In AWS, set a budget alert first (Billing > Budgets).
2. EC2 > Launch instance. Name: autodeploy. Image: Ubuntu. Type: a free-tier eligible one.
3. Create a key pair (.pem) and download it. Never upload it to GitHub.
4. Security group: allow SSH (22) and HTTP (80) from Anywhere (GitHub's servers need SSH access).
5. Launch, then click **Connect > EC2 Instance Connect** and run:

       sudo apt update && sudo apt install -y docker.io

## 4. Connect GitHub to EC2
Repository > Settings > Secrets and variables > Actions.

**Secrets** tab, add:
- `EC2_HOST`: the instance's public IPv4 address
- `EC2_USER`: ubuntu
- `EC2_SSH_KEY`: the full text of the .pem file (open it in Notepad)

**Variables** tab, add:
- `DEPLOY_ENABLED`: true

## 5. Deploy
    git commit --allow-empty -m "Deploy"
    git push

When both jobs are green, open `http://YOUR_EC2_IP` (use http, not https).

## After your demo
Stop or terminate the instance to avoid charges. The public IP changes after a stop/start,
so update `EC2_HOST` if you restart it. Opening SSH to Anywhere is for this demo only.
