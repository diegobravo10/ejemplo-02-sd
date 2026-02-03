# Práctica de Microservicios con Docker Hub y Kubernetes

### Arquitectura del sistema
```
[ Navegador Web ]
        |
        v
[ Frontend (HTML/JS) ]
        |
        +--> Product Service (FastAPI) --> PostgreSQL Products
        |
        +--> Order Service (FastAPI)   --> PostgreSQL Orders
```

### Estructura del proyecto
```
product-order-k8s/
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   ├── app.js
│   └── Dockerfile
│
├── product-service/
│   ├── main.py
│   ├── models.py
│   ├── database.py
│   ├── schemas.py
│   └── Dockerfile
│
├── order-service/
│   ├── main.py
│   ├── models.py
│   ├── database.py
│   ├── schemas.py
│   └── Dockerfile
│
├── k8s/
│   ├── postgres-products.yml
│   ├── postgres-orders.yml
│   ├── product-deployment.yml
│   ├── order-deployment.yml
│   └── frontend-deployment.yml
│
└── README.md
```
### Flujo de trabajo correcto (IMPORTANTE)

1. Docker build
2. Docker push (Docker Hub)
3. Kubernetes pull automático

Kubernetes NO construye imágenes, solo las descarga desde Docker Hub.

## Docker Hub
### Iniciar sesión
```
docker login
```

### Construir y subir Product Service
```
cd product-service
docker build -t TU_USUARIO/product-service:1.1 .
docker push TU_USUARIO/product-service:1.1
```
### Construir y subir Order Service
```
cd ../order-service
docker build -t TU_USUARIO/order-service:1.1 .
docker push TU_USUARIO/order-service:1.1
```
### Construir y subir Frontend
```
cd ../frontend
docker build -t TU_USUARIO/frontend:1.0 .
docker push TU_USUARIO/frontend:1.0
```

### Verificación:
```
https://hub.docker.com/u/TU_USUARIO
```

## Kubernetes (Minikube)
### Levantar Minikube
```
minikube start
```
### Usar Docker interno de Minikube
```
minikube -p minikube docker-env | Invoke-Expression
```
### Desplegar PostgreSQL
```
kubectl apply -f k8s/postgres-products.yml
kubectl apply -f k8s/postgres-orders.yml
```
### Desplegar microservicios
```
kubectl apply -f k8s/product-deployment.yml
kubectl apply -f k8s/order-deployment.yml
```
### Desplegar frontend
```
kubectl apply -f k8s/frontend-deployment.yml
```
### Acceso a los servicios (port-forward)

El navegador no puede acceder directamente a servicios internos del clúster, por lo que se utiliza port-forward.
```
kubectl port-forward svc/product-service 8001:8000
kubectl port-forward svc/order-service 8002:8000
```

Frontend:
```
minikube service frontend
```