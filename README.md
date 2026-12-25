# 📝 NoteFlow – Serverless Notes Application

A modern, secure, serverless note-taking application built on AWS using a fully managed architecture. Users can securely sign up, sign in, and manage their personal notes through Amazon Cognito authentication.

## 🚀 Live Demo

**Application:** https://akshay0919.github.io/aws-serverless-notes-app/

---

## 📸 Preview

> Add screenshots of your application here.

- Login Page
- Dashboard
- Create Note
- Edit Note
- Delete Note

---

# ✨ Features

- 🔐 Secure user authentication with Amazon Cognito
- 👤 User Sign Up & Sign In
- 📝 Create notes
- 📖 View notes
- ✏️ Edit notes
- 🗑 Delete notes
- 🔍 Search notes
- 👥 User data isolation
- ⚡ Serverless backend
- 📱 Responsive UI
- 🌐 Live deployment using GitHub Pages

---

# 🏗 Architecture

```
GitHub Pages
      │
      ▼
Amazon Cognito
      │
      ▼
Amazon API Gateway
      │
      ▼
AWS Lambda
      │
      ▼
Amazon DynamoDB
```

---

# 🛠 AWS Services Used

- Amazon API Gateway
- AWS Lambda
- Amazon DynamoDB
- Amazon Cognito
- IAM
- CloudWatch
- GitHub Pages (Frontend Hosting)

---

# 🧰 Tech Stack

### Frontend

- HTML5
- CSS3
- Vanilla JavaScript

### Backend

- AWS Lambda (Python)
- Amazon API Gateway
- Amazon DynamoDB

### Authentication

- Amazon Cognito
- OAuth 2.0
- PKCE Authorization Flow

---

# 📂 Project Structure

```
aws-serverless-notes-app/
│
├── index.html
├── style.css
├── script.js
├── lambda/
│   └── lambda_function.py
└── README.md
```

---

# 🔄 Application Workflow

1. User opens the application.
2. User signs in using Amazon Cognito.
3. Cognito returns an access token.
4. Frontend sends authenticated requests to API Gateway.
5. API Gateway invokes Lambda.
6. Lambda validates the user identity.
7. Lambda performs CRUD operations in DynamoDB.
8. User receives only their own notes.

---
---

# 🚀 Deployment

### Frontend

- GitHub Pages

### Backend

- Amazon API Gateway
- AWS Lambda
- Amazon DynamoDB

### Authentication

- Amazon Cognito Hosted UI

---

# 🔒 Security

- Amazon Cognito authentication
- JWT-based authorization
- User-specific data isolation
- IAM least privilege access
- CORS configured
- PKCE authentication flow


# 📚 What I Learned

During this project I gained hands-on experience with:

- Designing serverless architectures on AWS
- Building REST APIs using API Gateway
- Developing AWS Lambda functions
- Working with DynamoDB
- Implementing Amazon Cognito authentication
- OAuth 2.0 & PKCE authentication flow
- Configuring IAM permissions
- Deploying static applications
- Integrating frontend and backend services
- Debugging cloud applications using CloudWatch

Please consider giving it a ⭐ on GitHub.
