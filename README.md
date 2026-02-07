# 🚀 AI Interview Agent

A revolutionary AI-powered interview evaluation platform that provides multi-dimensional scoring and comprehensive feedback for job candidates. Built for hackathons and professional recruitment.

## ✨ Features

- **5 Diverse Question Types**: Technical, Behavioral, Situational, Problem-Solving, and Leadership questions
- **Role-Specific Interviews**: Tailored questions for 6 different tech roles (Backend Developer, Frontend Developer, Full Stack Developer, Data Scientist, DevOps Engineer, Product Manager)
- **Real-time AI Scoring**: Multi-dimensional evaluation across Clarity, Technical Accuracy, Completeness, Confidence, and Overall Score
- **Interactive UI**: Progress bar, 5-minute timer per question, responsive design
- **PDF Reports**: Automated scorecard generation and download
- **Firebase Integration**: Secure data storage for interview results
- **CORS Enabled**: Full-stack communication between React frontend and FastAPI backend

## 🛠 Tech Stack

### Backend
- **FastAPI**: High-performance async web framework
- **OpenAI API**: AI-powered question generation and answer evaluation
- **Firebase Admin**: Secure database operations
- **ReportLab**: PDF report generation
- **Pydantic**: Data validation and serialization

### Frontend
- **React**: Modern JavaScript library for UI
- **CSS3**: Custom styling with gradients and animations
- **Fetch API**: RESTful communication with backend

## 📋 Prerequisites

- Python 3.8+
- Node.js 14+
- Firebase project with Firestore enabled
- OpenAI API key

## 🚀 Installation

### Backend Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd ai-interview-agent
   ```

2. **Install Python dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure Firebase**
   - Place your Firebase service account key in `backend/serviceAccountKey.json`
   - Update `backend/firebase_config.py` if needed

4. **Set OpenAI API Key**
   - Add your OpenAI API key to environment variables or configure in `backend/llm.py`

### Frontend Setup

1. **Navigate to frontend directory**
   ```bash
   cd frontend
   ```

2. **Install Node dependencies**
   ```bash
   npm install
   ```

## 🎯 Usage

### Running the Application

1. **Start the Backend Server**
   ```bash
   uvicorn backend.main:app --reload
   ```
   Server will run on `http://127.0.0.1:8000`

2. **Start the Frontend**
   ```bash
   cd frontend
   npm start
   ```
   Frontend will run on `http://localhost:3000`

3. **Access the Application**
   - Open `http://localhost:3000` in your browser
   - Select your desired role
   - Start the 5-question interview
   - Answer questions within the 5-minute time limit
   - View scores and download PDF report

### API Endpoints

- `GET /question?role={role}&type={type}`: Get AI-generated question
- `POST /answer`: Submit answer and get AI evaluation
- `GET /download-report`: Download PDF scorecard
- `GET /test-firebase`: Test Firebase connectivity
- `GET /get-firebase-data`: Retrieve stored interview data

## 📊 Scoring System

Each answer is evaluated on a 10-point scale across:

- **Clarity**: Communication effectiveness
- **Technical Accuracy**: Correctness of technical content
- **Completeness**: Thoroughness of response
- **Confidence**: Assuredness in delivery
- **Overall Score**: Weighted average of all metrics

## 🔧 Configuration

### Firebase Setup
1. Create a Firebase project at https://console.firebase.google.com/
2. Enable Firestore Database
3. Generate a service account key
4. Place the key file as `backend/serviceAccountKey.json`

### OpenAI Configuration
- Set your API key in `backend/llm.py`
- Adjust model parameters for different response styles

## 🧪 Testing

### Backend Testing
```bash
# Test question generation
curl "http://localhost:8000/question?role=Backend%20Developer&type=technical"

# Test answer evaluation
curl -X POST "http://localhost:8000/answer" \
  -H "Content-Type: application/json" \
  -d '{"role":"Backend Developer","answer":"Test answer","question":"Test question"}'
```

### Frontend Testing
- Navigate through all interview flows
- Test timer functionality
- Verify PDF download
- Check responsive design on different screen sizes

## 📁 Project Structure

```
ai-interview-agent/
├── backend/
│   ├── main.py              # FastAPI application
│   ├── llm.py               # OpenAI integration
│   ├── scoring.py           # Scoring algorithms
│   ├── report.py            # PDF generation
│   ├── firebase_config.py   # Firebase setup
│   └── serviceAccountKey.json
├── frontend/
│   ├── src/
│   │   ├── App.js           # Main React component
│   │   ├── App.css          # Styling
│   │   └── index.js         # React entry point
│   ├── public/
│   │   └── index.html       # HTML template
│   └── package.json         # Node dependencies
├── requirements.txt         # Python dependencies
└── README.md               # This file
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- OpenAI for GPT models
- Firebase for backend services
- FastAPI and React communities
- Hackathon organizers

## 📞 Support

For questions or issues:
- Create an issue in the repository
- Contact the development team

---

**Built with ❤️ for hackathons and recruitment innovation**
