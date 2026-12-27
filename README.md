# Cloud Activity 1 — PaaS Deployment

A lightweight Flask web application developed to demonstrates the Platform-as-a-Service (PaaS) cloud computing model by deploying a web application without manually provisioning or managing the underlying infrastructure.

## Live Demo

[Visit the deployed application](https://cloud-activity-1-3atq.onrender.com/)

## Overview

The application accepts a user's name through a simple web form,
processes the input on the server, and displays a personalized
greeting.

## Technology Stack

| Technology | Purpose |
| --- | --- |
| Python & Flask | Backend and request handling |
| HTML & CSS | User interface |
| Gunicorn | WSGI application server |
| GitHub | Source control |
| Render | Cloud hosting and deployment |

## Application Preview

![Application Preview](assets/preview.webp)

## Deployment

The application is hosted on Render using its managed Python
environment and integrated with GitHub for deployment.

- **Build command:** `pip install -r requirements.txt`
- **Start command:** `gunicorn app:app`

The underlying infrastructure is managed entirely by Render,
demonstrating the core principles of PaaS.
