# Solo Leveling App

A web-based self-improvement app that gamifies personal growth using a **skill tree** and **daily tasks**. Inspired by the "Solo Leveling" system, users complete tasks to earn points and level up their skills.

![Solo Leveling App Screenshot](https://via.placeholder.com/800x500?text=Solo+Leveling+App)

## Features
- **Task Management**: Create, track, and complete daily tasks.
- **Skill Tree**: Allocate points to level up skills like "Intelligence," "Strength," and "Creativity."
- **Gamification**: Earn points for completing tasks and watch your skills grow.
- **Open-Source**: Fully open-source and customizable.

## Tech Stack
- **Backend**: Flask (Python)
- **Database**: SQLite
- **Frontend**: Bootstrap (HTML/CSS/JS)

## Installation

### Prerequisites
- Python 3.8+
- pip

### Setup
1. Clone the repository:
   ```bash
   git clone https://github.com/Femirins/solo-leveling-app.git
   cd solo-leveling-app
   ```

2. Create and activate a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # Linux/macOS
   # OR
   venv\Scripts\activate  # Windows
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run the app:
   ```bash
   python -c "from app import create_app; app = create_app(); app.run(debug=True)"
   ```

5. Open your browser and navigate to:
   ```
   http://localhost:5000
   ```

## Project Structure
```
/solo-leveling-app
│
├── /app
│   ├── __init__.py       # Flask app initialization
│   ├── models.py         # Database models
│   ├── routes.py         # Flask routes
│   ├── forms.py          # WTForms for task creation
│   └── /templates        # HTML templates
│       ├── base.html
│       ├── index.html
│       ├── tasks.html
│       └── skill_tree.html
│
├── /static              # CSS, JS, images
├── config.py            # Flask configuration
├── requirements.txt     # Python dependencies
└── README.md            # Project documentation
```

## How It Works
1. **Create Tasks**: Add tasks with tags like "intelligence" or "strength."
2. **Complete Tasks**: Mark tasks as complete to earn points.
3. **Level Up**: Allocate points to skills in your skill tree.

## Future Enhancements
- **User Authentication**: Allow users to create accounts and save progress.
- **Social Features**: Share progress with friends and compete on leaderboards.
- **Mobile App**: Build a mobile version using Flutter or React Native.
- **AI Recommendations**: Use AI to suggest tasks based on user goals.

## License
This project is licensed under the **MIT License**. See the [LICENSE](LICENSE) file for details.

## Contributing
Contributions are welcome! Open an issue or submit a pull request.

## Contact
For questions or feedback, contact [Femirins](https://github.com/Femirins).