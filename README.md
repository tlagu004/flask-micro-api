

# Messenger API 🚀

A simple API for sending and receiving messages.

## Features

- 📤 Send messages
- 📥 Receive messages

## Technologies

- Python
- Flask
- SQLite (or other database)

## Setup

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd flask-micro-api
   ```
2. Create a virtual environment and activate it:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: `venv\Scripts\activate`
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the application:
   ```bash
   flask run
   ```

## API Endpoints

- `GET /`: Access Home Page
- `GET /hello`: Retrieve a hello message
- `POST /data`: Send a new message

### Screenshots
![GET Route](/imgs/get.png)
---
![POST Route](/imgs/post.png)
