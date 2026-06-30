# Industry-Oriented Generative AI Content Creation System

## Objective

To develop a Generative AI system capable of creating marketing and business content using prompt engineering techniques.

## Features

* Instagram Post Generation
* Marketing Email Generation
* Blog Outline Generation
* Advertisement Generation
* LinkedIn Post Generation
* Product Description Generation
* SEO Meta Description Generation
* Tone Selection
* Length Selection
* Copy Generated Content
* Download Generated Content

## Technologies Used

* Python
* Flask
* Hugging Face Transformers
* HTML
* CSS

## Project Structure

```
Generative-AI-Content-Creation-System
│
├── app.py
├── content_generator.py
├── prompts.py
├── requirements.txt
├── README.md
│
├── templates
│   └── index.html
│
└── static
    └── style.css
```

## Installation

### 1. Create Virtual Environment

```bash
python -m venv venv
```

### 2. Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
python -m pip install streamlit
python -m pip install transformers
python -m pip install torch
python -m pip install accelerate
```

### 4. Run Application

```bash
python -m streamlit run app.py
```

### 5. Open Browser

```
http://127.0.0.1:5000
```

## How It Works

1. User enters product details.
2. User selects content type, tone, and length.
3. Prompt templates are generated dynamically.
4. The AI model generates content.
5. Generated content is displayed on the webpage.
6. Content can be copied or downloaded as a TXT file.

## Future Enhancements

* Better AI Models
* Multi-language Support
* PDF Export
* User Authentication
* Content History Tracking

## Author

Project developed as part of a Generative AI academic project using Python, Flask, and Hugging Face Transformers.
