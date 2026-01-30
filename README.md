# Smart AI To-Do Assistant with Workload Prediction

## Overview
This project is a Django-based backend system that combines
rule-based AI with Machine Learning to analyze tasks and predict
how long they will take.

## Features
- AI-based task categorization & priority
- ML workload prediction (Linear Regression)
- Actual-time feedback loop
- Auto-retraining after X completed tasks
- Safe ML fallback logic

## Tech Stack
- Python
- Django
- Django REST Framework
- Scikit-learn
- Pandas

## Setup Instructions

### 1. Clone the repository
```bash
git clone https://github.com/your-username/smart-ai-todo.git
cd smart-ai-todo
```

### 2. Create virtual environment
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run migrations
```bash
python manage.py migrate
```

### 5. Seed dummy data
```bash
python manage.py seed_tasks
```

### 6. Train ML model
```bash
python manage.py train_workload_model
```

### 7. Start server
```bash
python manage.py runserver
```
