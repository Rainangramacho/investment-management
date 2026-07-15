# Investment Management System

Complete system for managing investments where organizations receive investments from investors, and investors can track investment progress, see how money is being applied to projects, and more.

## Project Structure

The project is divided into two main parts:

1. **Backend (API)** - `investment-managment-api/`
   - Built with Python and FastAPI
   - Responsible for all business logic and the database

2. **Frontend** - `investment-managment-front/`
   - Built with React + TypeScript + Vite
   - Web interface for interacting with the system

## Features

### 1. Website
- Home page with a system overview
- Intuitive navigation between sections

### 2. Investor Registration
- Investor registration with personal data
- Authentication and access control

### 3. Institution Registration
- Registration of institutions that receive investments
- Management of projects and received investments

### 4. Project Registration
- Creation and management of projects
- Definition of budget, deadlines, and status

### 5. Invoice Submission
- Upload of invoices related to investments
- Tracking of expenses and documentation

### 6. Dashboards
- **For Investors:**
  - View of supported projects
  - Tracking of investments made
  - Invoice metrics

- **For Institutions:**
  - Overview of projects
  - Total investments received
  - Statistics on activities, people, and results

### 7. Reports
- Detailed reports by investor
- Detailed reports by institution
- Filters by period
- Export for printing

## Technologies Used

### Backend
- Python 3.10+
- FastAPI
- SQLAlchemy
- PostgreSQL (or SQLite for development)
- JWT for authentication
- Pydantic for validation

### Frontend
- React 18
- TypeScript
- Vite
- React Router DOM
- React Query
- Axios
- date-fns

## Installation and Setup

### Backend

1. Enter the API directory:
```bash
cd investment-managment-api
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# or
venv\Scripts\activate  # Windows
```

3. Install the dependencies:
```bash
pip install -r requirements.txt
```

4. Configure the environment variables:
```bash
cp .env.example .env
# Edit the .env file with your settings
```

5. Start the server:
```bash
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`
Documentation: `http://localhost:8000/docs`

### Frontend

1. Enter the frontend directory:
```bash
cd investment-managment-front
```

2. Install the dependencies:
```bash
npm install
```

3. Start the development server:
```bash
npm run dev
```

The application will be available at `http://localhost:3000`

## Data Structure

### Main Entities

- **User**: System users (investors, institutions, admin)
- **Investor**: Investor profile
- **Institution**: Institution profile
- **Project**: Projects that receive investments
- **Investment**: Investments made
- **Invoice**: Investment invoices
- **ProjectActivity**: Activities carried out in the project
- **ProjectPerson**: People involved in the project
- **ProjectResult**: Results achieved by the project

## Usage Flow

1. **Registration**: Investors and institutions sign up in the system
2. **Login**: Authentication with email and password
3. **Project Creation**: Institutions create projects that need investment
4. **Investment**: Investors invest in projects
5. **Tracking**:
   - Institutions register activities, people, and results
   - Institutions upload invoices
   - Investors track progress through dashboards
6. **Reports**: Generation of detailed reports

## Next Steps

- [ ] Implement automated tests
- [ ] Add email notifications
- [ ] Implement charts in dashboards
- [ ] Add PDF report export
- [ ] Implement an investment approval system
- [ ] Add comments and feedback on projects
- [ ] Implement advanced search and filters

## Contributing

1. Fork the project
2. Create a branch for your feature (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License.
