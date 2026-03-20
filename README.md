# Rasa AI Bot

This project is a conversational AI assistant built using the [Rasa framework](https://rasa.com/).

## Features
- Natural Language Understanding (NLU) for intent classification and entity extraction.
- Dialogue management using Rasa SDK.
- Custom actions for dynamic responses.

## Prerequisites
- Python 3.8, 3.9, or 3.10
- [Rasa Open Source](https://rasa.com/docs/rasa/installation/)

## Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd "rasa ai"
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv rasa_env
   source rasa_env/bin/activate  # On Windows: rasa_env\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. (Optional) Create a `.env` file based on `.env.example` and fill in your secrets.

## How to Run

### 1. Train the model
```bash
rasa train
```

### 2. Run the Action Server (if you have custom actions)
```bash
rasa run actions
```

### 3. Talk to the bot
```bash
rasa shell
```

## Project Structure
- `data/`: NLU, stories, and rules files.
- `actions/`: Custom action code.
- `models/`: Trained models (excluded from Git).
- `config.yml`: Rasa configuration.
- `domain.yml`: Bot domain definition.
- `endpoints.yml`: Action and event broker endpoints.
- `credentials.yml`: Authentication for various platforms.


Demo Video:
To Watch the Demo Video:
https://drive.google.com/file/d/1OmKZ8aY6_p-vIefBwGVjAtWVoMG5nSxY/view?usp=sharing