# 🐳 docker-compose-db

Welcome to **docker-compose-db**! This is a friendly, hands-on learning project designed to help you take your first steps into DevOps. Here, you'll spin up a multi-container application featuring a lightweight Python Flask web app talking to a powerful PostgreSQL database, all orchestrated with a single command.

---

## What this project does
This project runs a two-container application: a Python Flask web server and a PostgreSQL database. When you visit the app in your browser, it connects to the database, records a visit count, and displays it back to you. It bridges the gap between writing code locally and running it in isolated, production-like environments, demonstrating how modern microservices communicate.

---

## What you will learn
* How to containerize a Python application using a `Dockerfile`.
* How to link multiple containers together using `docker-compose`.
* How database persistence works in Docker using volumes.
* How environment variables securely pass configuration secrets to containers.
* How automated CI workflows (`.github/workflows/ci.yml`) test your code on every push.

---

## Prerequisites
Before you begin, make sure you have the following tools installed on your machine:

* **Git**: To clone this repository.
* **Docker & Docker Compose**: To build and run the containers.

### Installation Commands

**macOS (using Homebrew):**