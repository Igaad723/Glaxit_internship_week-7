#  Sentiment Prediction API

### Project Overview

The purpose of this task is to convert a simple sentiment analysis model into a REST API using **FastAPI**. Instead of running the sentiment model directly from a Python program, users can send text to an API endpoint and receive the predicted sentiment in JSON format.

To make the project organized and easy to understand, the code is divided into separate files. Each file has a specific responsibility, making the project cleaner and easier to maintain.

---

# Project Structure

```
WEEK-7_GLAXIT-INTERNSHIP/
│
├── __pycache__/
│
├── main/
│   ├── client.py
│   ├── helper.py
│   └── model.py
│
├── api.py
├── requirements.txt
└── README.md
```

---

# Project Files

## api.py

This is the main FastAPI application.

It creates the API server, receives requests from users, calls the required functions from the helper and model files, and returns the prediction as a JSON response.

The API also provides interactive documentation using Swagger UI.

---

## model.py

This file contains the sentiment prediction logic.

The TextBlob library analyzes the input text and calculates its polarity score. Based on the polarity, the model classifies the text as:

- Positive
- Negative
- Neutral

This file is responsible only for prediction and does not interact with the API directly.

---

## helper.py

This file performs simple preprocessing before the text is analyzed.

Currently, it removes extra spaces from the beginning and end of the input text.

Separating preprocessing from the model keeps the project organized and allows additional preprocessing steps to be added easily in the future.

---

## client.py

This file is used to test the API.

It sends a sample request to the **/predict** endpoint and prints the response returned by the API.

It demonstrates how another application, such as a website or mobile app, can communicate with the API.

---

# Technologies Used

- Python
- FastAPI
- TextBlob
- Requests
- Uvicorn
- Pydantic

---

# Installing the Project

Open the project folder in Visual Studio Code.

Install all required libraries by running:

```bash
pip install -r requirements.txt
```

---

# Running the API

Start the FastAPI server by running:

```bash
uvicorn api:app --reload
```

If everything is working correctly, you will see:

```
INFO: Uvicorn running on http://127.0.0.1:8000
```

The API is now ready to receive requests.

---

# API Documentation

FastAPI automatically creates interactive API documentation.

Open your browser and visit:

```
http://127.0.0.1:8000/docs
```

From this page you can test the API directly without writing additional code.

---

# API Endpoint

## POST /predict

### Sample Request

```json
{
    "text": "I love learning Artificial Intelligence."
}
```

### Sample Response

```json
{
    "post": "I love learning Artificial Intelligence.",
    "sentiment": "Positive"
}
```

---

# Testing the API

Keep the API server running.

Open another terminal and execute:

```bash
python main/client.py
```

Example Output

```
{
    "post": "This internship is very interesting.",
    "sentiment": "Positive"
}
```

---

# How the Project Works

The project follows these simple steps:

1. The user sends text to the **/predict** endpoint.
2. **api.py** receives the request.
3. The input text is sent to **helper.py** for basic preprocessing.
4. The cleaned text is passed to **model.py**.
5. TextBlob analyzes the text and predicts whether it is Positive, Negative, or Neutral.
6. The prediction is returned to **api.py**.
7. FastAPI sends the result back to the user as a JSON response.

---

# Why the Project is Organized into Multiple Files

Each file in the project has a specific responsibility.

- **api.py** handles the API and user requests.
- **helper.py** prepares the input text.
- **model.py** performs the sentiment prediction.
- **client.py** tests the API by sending requests.

This modular structure makes the project easier to understand, debug, and extend.

---

# Features

- friendly implementation
- REST API using FastAPI
- Sentiment prediction using TextBlob
- JSON request and response format
- Interactive API documentation with Swagger UI
- Modular project structure
- Easy to modify and extend

---

# Learning Outcomes

After completing this project, you will understand how to:

- Build a REST API using FastAPI.
- Convert an AI model into an API service.
- Organize a Python project using multiple files.
- Send HTTP requests using Python.
- Test APIs with Swagger UI.
- Apply the concept of service separation.

---

# Future Improvements

This project can be extended by adding:

- Confidence score for predictions
- Prediction history
- Database integration
- User authentication
- Support for multiple languages
- More advanced transformer-based sentiment analysis models
- Deployment to cloud platforms

---

# Conclusion

This project demonstrates how a simple sentiment analysis model can be transformed into a reusable API using FastAPI.

By separating the API, preprocessing, prediction logic, and testing into different files, the project follows a clean and organized structure while introducing the concepts of AI system architecture, APIs for AI models, and service separation.

---

## Author
Abdul Ahad

**Topic:** AI System Architecture

**Tool Used:** FastAPI