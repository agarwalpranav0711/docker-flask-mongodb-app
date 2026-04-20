# 🚀 Docker Flask MongoDB App

A beginner-friendly **multi-container Docker project** that demonstrates how to build a backend system using:

* 🐍 Flask (Python backend)
* 🍃 MongoDB (database)
* 🐳 Docker & Docker Compose

---

## 📌 Features

* Run Flask app inside Docker
* Run MongoDB in a separate container
* Connect backend to database
* Store and retrieve data
* Persist data using Docker volumes
* Manage everything using Docker Compose

---

## 🧠 Architecture

Browser → Flask (Container) → MongoDB (Container)

---

## ⚙️ Tech Stack

* Python (Flask)
* MongoDB
* Docker
* Docker Compose

---

## 🚀 How to Run

```bash
docker-compose up --build
```

Open in browser:

```
http://localhost:5000
```

---

## 📡 API Endpoints

### ➤ Insert Data

```
GET /
```

Stores a message in MongoDB

---

### ➤ Get Data

```
GET /data
```

Returns all stored messages

---

## 💾 Data Persistence

This project uses Docker volumes to store data:

* Data remains even after restarting containers
* To delete data:

```bash
docker-compose down -v
```

---

## 📂 Project Structure

```
.
├── app.py
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

---

## 🎯 What I Learned

* Docker basics (image, container)
* Docker Compose for multi-container apps
* Container networking
* Volume-based persistence
* Backend + database integration

---

## 🚀 Future Improvements

* Add frontend (React)
* Convert to REST API (JSON responses)
* Add authentication
* Deploy to cloud

---

## 📚 Note

This project was built as part of my learning journey in Docker.
I focused on understanding containerization, multi-container setups, and data persistence using volumes.

---

## 👨‍💻 Author

Pranav
