import React, { useState, useEffect } from 'react';
import './App.css';

function App() {
  const [questions, setQuestions] = useState([]);
  const [currentQuestionIndex, setCurrentQuestionIndex] = useState(0);
  const [answer, setAnswer] = useState('');
  const [scoresList, setScoresList] = useState([]);
  const [loading, setLoading] = useState(false);
  const [interviewStarted, setInterviewStarted] = useState(false);
  const [role, setRole] = useState('Backend Developer');
  const [timeLeft, setTimeLeft] = useState(300); // 5 minutes per question
  const [isRecording, setIsRecording] = useState(false);
  const [interviewHistory, setInterviewHistory] = useState([]);
  const [voiceTranscript, setVoiceTranscript] = useState('');
  const [recognition, setRecognition] = useState(null);
  const [interviewCompleted, setInterviewCompleted] = useState(false);

  const questionTypes = ['technical', 'behavioral', 'situational', 'problem_solving', 'leadership'];

  // Timer effect
  React.useEffect(() => {
    let timer;
    if (interviewStarted && timeLeft > 0 && scoresList.length < 5) {
      timer = setTimeout(() => setTimeLeft(timeLeft - 1), 1000);
    } else if (timeLeft === 0 && scoresList.length < 5) {
      // Auto-submit when time runs out
      submitAnswer(true);
    }
    return () => clearTimeout(timer);
  }, [interviewStarted, timeLeft, scoresList.length]);

  const startInterview = async () => {
    setLoading(true);
    const newQuestions = [];
    for (let i = 0; i < 5; i++) {
      try {
        const type = questionTypes[i % questionTypes.length];
        const res = await fetch(`http://localhost:8000/question?role=${encodeURIComponent(role)}&type=${type}`);
        const data = await res.json();
        newQuestions.push({ question: data.question, type });
      } catch (error) {
        console.error('Error fetching question:', error);
      }
    }
    setQuestions(newQuestions);
    setInterviewStarted(true);
    setLoading(false);
  };

  const submitAnswer = async (autoSubmit = false) => {
    if (!autoSubmit && !answer.trim()) return;

    setLoading(true);
    try {
      const res = await fetch('http://localhost:8000/answer', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ role, answer: autoSubmit ? 'Time ran out - no answer provided' : answer, question: questions[currentQuestionIndex].question })
      });
      const data = await res.json();
      setScoresList(prev => [...prev, data.scores]);
      setAnswer('');
      if (currentQuestionIndex < 4) {
        setCurrentQuestionIndex(prev => prev + 1);
        setTimeLeft(300); // Reset timer for next question
      } else {
        setInterviewCompleted(true);
      }
    } catch (error) {
      console.error('Error submitting answer:', error);
    }
    setLoading(false);
  };

  const downloadReport = async () => {
    try {
      const response = await fetch('http://localhost:8000/download-report');
      if (response.ok) {
        const blob = await response.blob();
        const url = window.URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = 'interview_scorecard.pdf';
        document.body.appendChild(a);
        a.click();
        window.URL.revokeObjectURL(url);
        document.body.removeChild(a);
      } else {
        alert('Error downloading report. Please try again.');
      }
    } catch (error) {
      console.error('Download error:', error);
      alert('Error downloading report. Please try again.');
    }
  };

  return (
    <div className="App">
      <header className="App-header">
        <h1>🚀 AI Interview Agent</h1>
        <p>Revolutionary AI-powered interview evaluation with multi-dimensional scoring</p>
        <p>✨ Features: 5 Question Types | Role-Specific Questions | Real-time Scoring | PDF Reports</p>
      </header>

      <div className="container">
        <div className="interview-section">
          <h2>Start Your Interview</h2>
          {!interviewStarted && (
            <div>
              <label htmlFor="role-select">Select Role:</label>
              <select id="role-select" value={role} onChange={(e) => setRole(e.target.value)}>
                <option value="Backend Developer">Backend Developer</option>
                <option value="Frontend Developer">Frontend Developer</option>
                <option value="Full Stack Developer">Full Stack Developer</option>
                <option value="Data Scientist">Data Scientist</option>
                <option value="DevOps Engineer">DevOps Engineer</option>
                <option value="Product Manager">Product Manager</option>
              </select>
              <button onClick={startInterview} disabled={loading}>
                {loading ? 'Loading Questions...' : 'Start Interview (5 Questions)'}
              </button>
            </div>
          )}

          {interviewStarted && questions.length > 0 && scoresList.length < 5 && (
            <div className="question-box">
              <div className="progress-bar">
                <div className="progress" style={{width: `${((currentQuestionIndex + 1) / 5) * 100}%`}}></div>
              </div>
              <div className="timer">Time Left: {Math.floor(timeLeft / 60)}:{(timeLeft % 60).toString().padStart(2, '0')}</div>
              <h2>Question {currentQuestionIndex + 1} of 5 ({questions[currentQuestionIndex].type}):</h2>
              <p>{questions[currentQuestionIndex].question}</p>
              <textarea
                value={answer}
                onChange={(e) => setAnswer(e.target.value)}
                placeholder="Type your answer here..."
                rows="6"
              />
              <button onClick={submitAnswer} disabled={loading || !answer.trim()}>
                {loading ? 'Evaluating...' : 'Submit Answer'}
              </button>
            </div>
          )}

          {scoresList.length > 0 && (
            <div className="scores-box">
              <h2>Your Scores:</h2>
              {scoresList.map((scores, index) => (
                <div key={index} className="score-section">
                  <h3>Question {index + 1} Scores:</h3>
                  <div className="scores-grid">
                    <div className="score-item">
                      <span className="score-label">Clarity</span>
                      <span className="score-value">{scores.clarity}/10</span>
                    </div>
                    <div className="score-item">
                      <span className="score-label">Technical Accuracy</span>
                      <span className="score-value">{scores.technical_accuracy}/10</span>
                    </div>
                    <div className="score-item">
                      <span className="score-label">Completeness</span>
                      <span className="score-value">{scores.completeness}/10</span>
                    </div>
                    <div className="score-item">
                      <span className="score-label">Confidence</span>
                      <span className="score-value">{scores.confidence}/10</span>
                    </div>
                    <div className="score-item overall">
                      <span className="score-label">Overall Score</span>
                      <span className="score-value">{scores.overall}/10</span>
                    </div>
                  </div>
                </div>
              ))}
              {scoresList.length === 5 && (
                <button onClick={downloadReport} style={{background: 'linear-gradient(135deg, #28a745 0%, #20c997 100%)'}}>
                  📄 Download PDF Report
                </button>
              )}
            </div>
          )}
        </div>
      </div>
    </div>
  );
}

export default App;
