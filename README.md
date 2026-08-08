# 🤖 AI Recommendation Logic

## 📌 Project Overview

**AI Recommendation Logic** is a simple recommendation system that suggests suitable items to users based on their preferences and interests.

The system takes user input, compares it with predefined item categories using **pattern matching and similarity logic**, calculates a matching score, and displays the most relevant recommendations.

This project demonstrates the basic concepts behind recommendation systems in an easy-to-understand way.

---

## 🎯 Goal

To create a simple AI-based recommendation system that collects user preferences or interests, matches them with available items using logical similarity and pattern-matching techniques, and displays personalized recommendations.

---

## ❓ Problem Statement

Users often have many choices and may find it difficult to select the most suitable option.

A recommendation system can solve this problem by analyzing user preferences and suggesting items that match their interests.

---

## 💡 Solution

The project uses a simple **preference-matching algorithm**:

1. Take user interests as input.
2. Store available items with their categories/features.
3. Compare the user's preferences with each item's features.
4. Calculate a matching score.
5. Sort items according to their scores.
6. Display the best matching recommendations.

---

## ⚙️ How It Works

```text
User Input
    ↓
User Preferences
    ↓
Compare With Item Features
    ↓
Calculate Matching Score
    ↓
Rank Recommendations
    ↓
Display Recommended Items
```

---

## 🧠 Recommendation Logic

For example, if a user selects:

```text
action, science fiction
```

The system compares these preferences with available movies.

| Movie        | Matching Preferences    | Score |
| ------------ | ----------------------- | ----: |
| Inception    | action, science fiction |     2 |
| Avengers     | action                  |     1 |
| Interstellar | science fiction         |     1 |
| John Wick    | action                  |     1 |

The movie with the highest score is recommended first.

---

## 🛠️ Technologies Used

* **Python 3**
* Lists
* Dictionaries
* Loops
* Conditional Statements
* String Processing
* Sorting
* Basic Recommendation Logic

---

## 📂 Project Structure

```text
AI-Recommendation-Logic/
│
├── recommendation.py
└── README.md
```

---

## ▶️ How to Run

### 1. Install Python

Make sure Python 3 is installed on your computer.

Check the installation:

```bash
python --version
```

or:

```bash
py --version
```

### 2. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 3. Open the Project Folder

```bash
cd AI-Recommendation-Logic
```

### 4. Run the Program

```bash
python recommendation.py
```

On Windows, you can also use:

```bash
py recommendation.py
```

---

## 💻 Example

### Input

```text
Enter your interests separated by comma:
action, science fiction
```

### Output

```text
========== RECOMMENDATIONS ==========

Inception → Match Score: 2
Avengers → Match Score: 1
John Wick → Match Score: 1
Interstellar → Match Score: 1
```

---

## 🔑 Key Skills

This project helps demonstrate:

* Logic Building
* Pattern Matching
* User Input Handling
* Data Structures
* Similarity-Based Recommendation
* Score Calculation
* Ranking and Sorting
* Basic AI Concepts

---

## 🚀 Future Improvements

The project can be improved by adding:

* Machine Learning-based recommendations
* User login and profiles
* Database integration
* More recommendation categories
* Collaborative filtering
* Content-based filtering
* Recommendation history
* Web interface using Flask or Streamlit
* Personalized recommendations using real user data

---

## 📚 Learning Outcome

After completing this project, you will understand how a basic recommendation system works and how user preferences can be converted into matching scores to generate personalized recommendations.

---

## 👨‍💻 Author

**Triymbak Kumar**

B.Tech – Computer Science Engineering

---

## 📄 License

This project is created for **educational and learning purposes**.
