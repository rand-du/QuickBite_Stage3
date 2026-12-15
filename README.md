# QuickBite – University Cafeteria Pre-Order System

## About the Project

QuickBite is a university cafeteria pre-order system developed as part of our Software Engineering course at Al al-Bayt University.

The idea came from a simple problem we noticed at university. Students sometimes have limited time between lectures and may spend a lot of that time waiting to order or collect their meals.

We wanted to make this process easier by allowing students to browse the cafeteria menu and place their orders in advance.

The system also gives cafeteria staff a way to manage menu items and handle incoming orders.

## Project Objectives

- Make ordering meals at the university cafeteria easier.
- Help students save time between lectures.
- Allow students to browse available meals and create orders.
- Help cafeteria staff manage menu items and order statuses.
- Keep order information organized in a database.

## Main Features

The system is based on five main functional requirements:

1. **Authentication & Roles:** Students and cafeteria staff can access the system according to their roles.
2. **Browse & Search:** Students can view and search available cafeteria meals.
3. **Create Orders:** Students can select meals, enter quantities, and submit their orders.
4. **Update & Cancel Orders:** Students can track and cancel eligible orders, while staff can update order statuses.
5. **Admin & Reports:** Cafeteria staff can manage menu items and review incoming orders.

## Technologies Used

- **Python:** Main programming language.
- **Flask:** Backend web framework.
- **SQLite:** Database management.
- **HTML:** Web page structure.
- **CSS:** Page styling.
- **Pytest:** Unit testing.

## Project Structure

```text
QuickBite_Stage3/
│
├── database/
├── services/
├── tests/
├── templates/
├── static/
├── app.py
├── quickbite.db
├── requirements.txt
├── README.md
└── .gitignore
```

## Database Design

The system uses four main relational tables:

- **Users:** Stores user account information and roles.
- **MenuItems:** Stores meal information, prices, and availability.
- **Orders:** Stores student orders and their details.
- **OrderItems:** Connects orders with the selected meals and quantities.

## How to Run the Project

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the project folder

```bash
cd QuickBite_Stage3
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment (Windows)

```powershell
venv\Scripts\Activate
```

### 5. Install the required packages

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python app.py
```

Open the local address displayed in the terminal in your browser.

## Running Tests

To execute the automated tests, run:

```bash
python -m pytest -v
```

The test files are organized inside the `tests/` directory.

## Team Members

**Team ARNT – Section S1**

| Name | Responsibility |
|---|---|
| Rand Ghazi Mohammad Ribi | Team Leader – Backend CRUD & Business Logic |
| Nagham Yaser Ghazi Samara | Analysis & Use Case Modeling |
| Abrar Ayed Eid Al-Khazaleh | System Architecture & Database Design |
| Njoud Khalaf Jumaa Al-Masalha | Frontend UI & User Flows |
| Tabarak Zakaria Fakhri Ahmad | Testing, QA & Documentation |

## Course Information

- **Course:** Software Engineering (901341)
- **University:** Al al-Bayt University
- **Instructor:** Prof. Omar Shatanwi
- **Project:** QuickBite
- **Stage:** Stage 3 – Implementation & Testing

---

This project was developed as a team effort as part of our Software Engineering course. Our goal was to apply what we learned about software design, databases, implementation, and testing to solve a practical problem in the university environment.
