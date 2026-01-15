# Bookstore API with Flask, MongoDB, Docker, and Kubernetes

A simple Bookstore CRUD API built with Flask and MongoDB, containerized with Docker, deployed to Kubernetes with persistent storage and ConfigMaps.

## Features
- Flask REST API
- MongoDB for storage
- Dockerized application
- Kubernetes Deployment + Service
- Persistent Volume for MongoDB
- ConfigMap for environment variables
- NodePort for external access

## Endpoints
GET /books  
POST /books  
PUT /books/<id>  
DELETE /books/<id>  

## How to Run
docker build -t bookstore-app .  
kubectl apply -f mongo-pvc.yaml  
kubectl apply -f mongo-deployment.yaml  
kubectl apply -f mongo-service.yaml  
kubectl apply -f flask-configmap.yaml  
kubectl apply -f flask-deployment.yaml  
kubectl apply -f flask-service.yaml  
