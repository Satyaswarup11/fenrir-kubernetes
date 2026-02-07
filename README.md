# Fenrir Kubernetes Microservices Application

This project demonstrates deploying a microservices-based Flask application using Docker and Kubernetes.
It includes a frontend, backend, MongoDB database, and Mongo Express UI, all running as Kubernetes services.

This repository serves as a learning and reference project for Docker, Kubernetes, and microservices architecture.

---

# Architecture Overview

The application consists of 4 microservices:

```
Frontend (Flask UI)
        │
        ▼
Backend (Flask API)
        │
        ▼
MongoDB (Database)
        │
        ▼
Mongo Express (Database UI)
```

All services are containerized using Docker and orchestrated using Kubernetes.

---

# Repository Structure

```
fenrir-kubernetes/
│
├── backend/
│   ├── app.py
│   ├── connections.py
│   ├── requirements.txt
│   └── Dockerfile
│
├── frontend/
│   ├── app.py
│   ├── templates/
│   │    └── index.html
│   ├── requirements.txt
│   └── Dockerfile
│
├── k8s/
│   ├── mongo.yaml
│   ├── mongo-express.yaml
│   ├── backend.yaml
│   └── frontend.yaml
│
│
└── README.md
```

---

# What each service does

## Frontend

Flask web application that:

• Displays names stored in MongoDB
• Fetches data from backend service
• Shows environment variables

Runs on port:

```
3000
```

---

## Backend

Flask API that:

Provides endpoints:

```
GET /api/get
→ Returns all names from MongoDB

GET /api/add/<name>
→ Adds a new name to MongoDB
```

Runs on port:

```
5000
```

---

## MongoDB

Database service that stores:

```
database: fenrir_database
collection: names
```

Runs on port:

```
27017
```

---

## Mongo Express

Web UI for MongoDB.

Access database visually.

Runs on port:

```
8081
```

---

# Docker Images

Docker Hub images used:

```
satya396/fenrir-frontend
satya396/fenrir-backend
mongo
mongo-express
```

---

# Requirements

Install the following:

• Docker Desktop
• Kubernetes (kind / Docker Desktop Kubernetes)
• kubectl
• Git

---

# How to Run the Application

Follow these steps:

---

## Step 1: Start Docker Desktop

Make sure Docker Desktop is running.

Verify:

```
docker ps
```

---

## Step 2: Start Kubernetes cluster (if using kind)

```
kind create cluster --name fenrir
```

Verify:

```
kubectl get nodes
```

---

## Step 3: Create namespace

```
kubectl create namespace fenrir
```

Verify:

```
kubectl get namespaces
```

---

## Step 4: Deploy all services

Navigate to k8s folder:

```
cd k8s
```

Apply configs:

```
kubectl apply -f . -n fenrir
```

Verify pods:

```
kubectl get pods -n fenrir
```

You should see:

```
mongo
mongo-express
backend
frontend
```

All should be Running.

---

## Step 5: Access frontend

Port forward:

```
kubectl port-forward service/frontend 3000:80 -n fenrir
```

Open browser:

```
http://localhost:3000
```

---

## Step 6: Access Mongo Express

Port forward:

```
kubectl port-forward service/mongo-express 8081:8081 -n fenrir
```

Open:

```
http://localhost:8081
```

---

# Kubernetes Concepts Used

This project uses:

• Namespace
• Deployment
• Service
• Pods
• ClusterIP
• Service discovery
• Environment variables

---

# How services communicate in Kubernetes

Backend connects to Mongo using:

```
mongo.fenrir.svc.cluster.local
```

Frontend connects to backend using:

```
backend.fenrir.svc.cluster.local
```

This is Kubernetes internal DNS.

---

# Useful Commands

Check pods:

```
kubectl get pods -n fenrir
```

Check services:

```
kubectl get svc -n fenrir
```

Check deployments:

```
kubectl get deployments -n fenrir
```

Check logs:

```
kubectl logs deployment/backend -n fenrir
```

Restart deployment:

```
kubectl rollout restart deployment/backend -n fenrir
```

Delete everything:

```
kubectl delete namespace fenrir
```

---

# How to update application

If code changes:

Step 1: Build image

```
docker build -t satya396/fenrir-backend .
```

Step 2: Push image

```
docker push satya396/fenrir-backend
```

Step 3: Restart deployment

```
kubectl rollout restart deployment/backend -n fenrir
```

---

# Learning Goals of this Project

This project helped learn:

• Docker containerization
• Kubernetes deployments
• Kubernetes services
• Microservices architecture
• Service communication
• MongoDB integration
• Debugging Kubernetes pods

---



