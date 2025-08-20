# Startup Expense Tracker

A clean, modern web application for tracking shared expenses and financing between startup partners. Built with Flask backend and a responsive frontend using Tailwind CSS and Alpine.js.

## Features

### Core Functionality
- **Monthly Expense Tracking**: View expenses organized by year and month
- **Shared Financing**: Track percentage contributions from each person
- **Recurring Expenses**: Mark subscriptions and monthly recurring costs
- **Tagging System**: Categorize expenses (furniture, IT, subscriptions, etc.)
- **Real-time Calculations**: Automatic calculation of individual contributions

### User Interface
- **Modern Design**: Clean, responsive interface using Tailwind CSS
- **Interactive Cards**: Click to expand monthly expense details
- **Summary Dashboard**: Overview of total spending and individual contributions
- **Modal Forms**: Easy add/edit expense forms
- **Real-time Updates**: No page refresh needed

### Security & Data
- **SQLite Database**: Simple, file-based storage
- **Input Validation**: Server-side validation for all inputs
- **Error Handling**: Graceful error handling and user feedback
- **CORS Support**: Ready for cloudflare tunneling

## Quick Start

### Prerequisites
- Python 3.7+
- pip (Python package manager)

### Installation

#### Option 1: Docker (Recommended)

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd startup-expense-tracker
   ```

2. **Deploy with Docker**
   ```bash
   ./deploy.sh
   ```

3. **Access the application**
   - Open your browser and go to `http://localhost:5000`
   - The application will automatically create the database on first run

#### Option 2: Local Python Installation

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd startup-expense-tracker
   ```

2. **Create virtual environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   python run.py
   # or
   python app.py
   ```

5. **Access the application**
   - Open your browser and go to `http://localhost:5000`
   - The application will automatically create the database on first run

### Production Deployment

For production deployment, consider:

1. **Set a secure secret key**:
   ```bash
   export SECRET_KEY="your-secure-secret-key-here"
   ```

2. **Use a production WSGI server**:
   ```bash
   pip install gunicorn
   gunicorn -w 4 -b 0.0.0.0:5000 app:app
   ```

3. **For Cloudflare tunneling**:
   - The app is configured to run on `0.0.0.0:5000`
   - Use Cloudflare Tunnel to expose the local server
   - No additional configuration needed

## Usage Guide

### Adding Expenses

1. Click the "Add Expense" button in the header
2. Fill in the expense details:
   - **Title**: Name of the expense
   - **Amount**: Cost in euros
   - **Order Date**: When the expense was ordered
   - **Recurring**: Check if it's a monthly subscription
   - **Person A/B %**: How much each person contributed (must sum to 100%)
   - **Tags**: Comma-separated tags for categorization

### Viewing Expenses

- **Monthly Overview**: Click on any month card to expand and see individual expenses
- **Summary Cards**: View total spending and individual contributions at the top
- **Edit/Delete**: Use the edit and delete buttons on each expense item

### Expense Categories

Common tags you might use:
- `furniture` - Office furniture and equipment
- `it` - IT equipment and software
- `subscription` - Monthly services and subscriptions
- `marketing` - Marketing and advertising costs
- `legal` - Legal fees and registrations
- `travel` - Business travel expenses
- `utilities` - Office utilities and rent

## API Endpoints

The application provides a RESTful API:

- `GET /api/expenses` - Get all expenses grouped by year/month
- `POST /api/expenses` - Create a new expense
- `PUT /api/expenses/<id>` - Update an existing expense
- `DELETE /api/expenses/<id>` - Delete an expense
- `GET /api/summary` - Get spending summary by person and month
- `GET /api/tags` - Get all unique tags

## Database Schema

The application uses SQLite with the following schema:

```sql
CREATE TABLE expense_item (
    id INTEGER PRIMARY KEY,
    title VARCHAR(200) NOT NULL,
    amount FLOAT NOT NULL,
    order_date DATE NOT NULL,
    is_recurring BOOLEAN DEFAULT FALSE,
    person_a_percent FLOAT DEFAULT 50.0,
    person_b_percent FLOAT DEFAULT 50.0,
    tags VARCHAR(500) DEFAULT '',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

## Development

### Project Structure
```
startup-expense-tracker/
├── app.py              # Main Flask application
├── config.py           # Configuration settings
├── requirements.txt    # Python dependencies
├── run.py             # Easy startup script
├── deploy.sh          # Docker deployment script
├── Dockerfile         # Docker container definition
├── docker-compose.yml # Docker Compose configuration
├── .env.example       # Example environment variables
├── templates/         # HTML templates
│   └── index.html    # Main application page
├── static/           # Static assets (CSS, JS)
└── data/             # Database storage (created by Docker)
```

### Adding Features

The application is designed to be easily extensible:

1. **New Fields**: Add columns to the `ExpenseItem` model
2. **New Views**: Add routes in `app.py`
3. **UI Changes**: Modify the HTML template and Alpine.js functions
4. **Styling**: Customize Tailwind CSS classes

## Security Considerations

- **Input Validation**: All user inputs are validated server-side
- **SQL Injection Protection**: Using SQLAlchemy ORM
- **XSS Protection**: Proper escaping in templates
- **CSRF Protection**: Consider adding Flask-WTF for forms in production

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For issues and questions:
1. Check the existing issues
2. Create a new issue with detailed information
3. Include steps to reproduce the problem

---

**Built with ❤️ for startup founders who need to track shared expenses efficiently.**
