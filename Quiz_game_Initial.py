import base64
import mimetypes
import os

import streamlit as st
import streamlit.components.v1 as components

# Set page configuration
st.set_page_config(page_title="EC3 Block 1 Orientation Quiz", layout="wide")

# Hide Streamlit's default hamburger menu and footer
hide_st_style = """
            <style>
            #MainMenu {visibility: hidden;}
            footer {visibility: hidden;}
            header {visibility: hidden;}
            </style>
            """
st.markdown(hide_st_style, unsafe_allow_html=True)

st.title("🎓 EnglishConnect 3 - Block 1 Orientation Quiz")
st.markdown("Test your knowledge on the important facts from the Block 1 Orientation!")

# The HTML/CSS/JS for the interactive quiz game
quiz_html = """
<!DOCTYPE html>
<html>
<head>
<style>
    body {
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        background-color: #f9f9f9;
        color: black;
        margin: 0;
        padding: 20px;
    }
    
    /* Square Scoreboard in the upper left */
    .score-box {
        position: absolute;
        top: 20px;
        left: 20px;
        width: 120px;
        height: 120px;
        background-color: #2c3e50;
        color: white;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        border-radius: 12px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        z-index: 10;
    }
    .score-label {
        font-size: 16px;
        font-weight: bold;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    .score-value {
        font-size: 36px;
        font-weight: bold;
        margin-top: 5px;
    }

    /* Quiz Container */
    .quiz-container {
        margin-top: 160px; 
        max-width: 800px;
        margin-left: auto;
        margin-right: auto;
        background: white;
        padding: 30px;
        border-radius: 12px;
        box-shadow: 0 4px 15px rgba(0,0,0,0.05);
    }

    /* Highly Visible Question Number Badge */
    .question-badge {
        background-color: #2c3e50;
        color: #FFD700;
        font-size: 22px;
        font-weight: 900;
        padding: 8px 20px;
        border-radius: 50px;
        display: inline-block;
        margin-bottom: 15px;
        letter-spacing: 1px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }

    .question-text {
        font-size: 22px;
        font-weight: 600;
        color: black;
        margin-bottom: 25px;
        line-height: 1.4;
    }

    /* Yellow Options with Black Text */
    .option-btn {
        display: block;
        width: 100%;
        padding: 18px;
        margin: 12px 0;
        background-color: #FFD700; /* Yellow */
        color: black; /* Black text */
        border: 2px solid #e6c200;
        font-size: 18px;
        font-weight: 500;
        cursor: pointer;
        border-radius: 8px;
        text-align: left;
        transition: all 0.2s ease;
    }
    .option-btn:hover:not(:disabled) {
        background-color: #ffdf33;
        transform: translateY(-2px);
    }
    .option-btn:disabled {
        cursor: not-allowed;
    }

    /* Correct Answer (Turns Solid Green) */
    .correct {
        background-color: #2ecc71 !important;
        color: white !important;
        border-color: #27ae60 !important;
    }

    /* Wrong Selected Answer (Turns Red) */
    .wrong {
        background-color: #e74c3c !important;
        color: white !important;
        border-color: #c0392b !important;
    }

    /* Actual Right Answer when wrong is selected (Turns GREEN and Blinks) */
    @keyframes blinkGreen {
        0% { opacity: 1; background-color: #2ecc71; }
        50% { opacity: 0.5; background-color: #27ae60; }
        100% { opacity: 1; background-color: #2ecc71; }
    }
    .blink-green {
        background-color: #2ecc71 !important;
        color: white !important;
        border-color: #27ae60 !important;
        animation: blinkGreen 1s infinite;
    }

    /* Bottom Buttons Container */
    .bottom-buttons {
        display: flex;
        justify-content: space-between;
        margin-top: 25px;
        gap: 15px;
    }

    .next-btn, .restart-btn, .finish-btn {
        padding: 15px 30px;
        border: none;
        border-radius: 8px;
        font-size: 18px;
        cursor: pointer;
        font-weight: bold;
        transition: background 0.2s;
    }

    .next-btn {
        background-color: #3498db;
        color: white;
        display: none; /* Hidden until answered */
    }
    .next-btn:hover { background-color: #2980b9; }

    .restart-btn {
        background-color: #95a5a6;
        color: white;
    }
    .restart-btn:hover { background-color: #7f8c8d; }

    .finish-btn {
        background-color: #2ecc71;
        color: white;
    }
    .finish-btn:hover { background-color: #27ae60; }

    .feedback {
        font-size: 20px;
        font-weight: bold;
        margin-top: 15px;
        min-height: 30px;
    }
    .feedback.correct-fb { color: #27ae60; }
    .feedback.wrong-fb { color: #c0392b; }
    
    .final-screen {
        text-align: center;
        padding: 40px;
    }
    .final-screen h2 {
        font-size: 32px;
        color: #2c3e50;
    }
</style>
</head>
<body>

<div class="score-box">
    <div class="score-label">Score</div>
    <div class="score-value" id="score-display">0/0</div>
</div>

<div class="quiz-container" id="quiz-area">
    <div id="question-text"></div>
    <div id="options-container"></div>
    <div class="feedback" id="feedback"></div>
    
    <!-- Bottom Buttons -->
    <div class="bottom-buttons">
        <button class="restart-btn" id="restart-btn" onclick="resetQuiz()">🔄 Refresh</button>
        <button class="finish-btn" id="finish-btn" onclick="showFinalScreen()">✅ Finish</button>
        <button class="next-btn" id="next-btn" onclick="nextQuestion()">Next ➔</button>
    </div>
</div>

<script>
    const questions = [
        {
            q: "When does the EC3 Portal open?",
            options: ["Thursday, January 7th", "Monday, January 4th", "February 18th", "January 11th"],
            answer: 1
        },
        {
            q: "When is the 1st Weekly Gathering?",
            options: ["Monday, January 4th", "January 11th", "Thursday, January 7th", "February 18th"],
            answer: 2
        },
        {
            q: "What is the Auto-Drop date if you don't complete the requirement?",
            options: ["January 4th", "January 7th", "February 18th", "January 11th"],
            answer: 3
        },
        {
            q: "According to Dr. Albert Mehrabian, what percentage of communication is body language?",
            options: ["25%", "55%", "75%", "10%"],
            answer: 1
        },
        {
            q: "How many learners are placed in each Breakout Room?",
            options: ["4 Learners", "3 Learners", "2 Learners", "1 Learner"],
            answer: 2
        },
        {
            q: "What are the requirements for the paragraph you must write?",
            options: [
                "Just a topic sentence",
                "Topic sentence, 2-3 supporting details, and a concluding sentence",
                "5 supporting details and no conclusion",
                "Only a concluding sentence"
            ],
            answer: 1
        },
        {
            q: "This EC3 Course is 7 weeks of a how many week course?",
            options: ["12 Week Course", "14 Week Course", "21 Week Course", "30 Week Course"],
            answer: 2
        },
        {
            q: "What time is the first gathering on Jan 7th?",
            options: ["8 am", "8 pm (20:00)", "10 pm (22:00)", "12 pm (12:00)"],
            answer: 1
        },
        {
            q: "What is the URL for the EC3 Online Self-Study Platform?",
            options: [
                "https://byu.pathway.edu", 
                "https://ec3.englishconnect.org/my-plan", 
                "https://englishconnect.org/ec3", 
                "https://portal.churchofjesuschrist.org"
            ],
            answer: 1
        },
        {
            q: "What are the 2 parts of this EC3 Course?",
            options: [
                "Part 1: Videos, Part 2: Quizzes",
                "Part 1: Self-Study Exercises, Part 2: Weekly Gatherings",
                "Part 1: Reading, Part 2: Writing",
                "Part 1: Group Work, Part 2: Solo Exams"
            ],
            answer: 1
        }
    ];

    let currentQ = 0;
    let score = 0;
    let answered = false;

    function loadQuestion() {
        answered = false;
        const qData = questions[currentQ];
        
        // Highly visible question number badge
        document.getElementById('question-text').innerHTML = `
            <span class="question-badge">QUESTION ${currentQ + 1}</span>
            <div class="question-text">${qData.q}</div>
        `;
        
        document.getElementById('feedback').innerText = '';
        document.getElementById('feedback').className = 'feedback';
        document.getElementById('next-btn').style.display = 'none';
        
        const optContainer = document.getElementById('options-container');
        optContainer.innerHTML = '';
        
        qData.options.forEach((opt, index) => {
            const btn = document.createElement('button');
            btn.className = 'option-btn';
            btn.innerHTML = `<strong>${String.fromCharCode(65 + index)}.</strong> ${opt}`;
            btn.onclick = () => selectAnswer(index, btn);
            optContainer.appendChild(btn);
        });
        
        updateScore();
    }

    function selectAnswer(selectedIndex, selectedBtn) {
        if (answered) return;
        answered = true;
        
        const qData = questions[currentQ];
        const allBtns = document.querySelectorAll('.option-btn');
        
        allBtns.forEach(btn => btn.disabled = true);

        if (selectedIndex === qData.answer) {
            selectedBtn.classList.add('correct');
            score++;
            document.getElementById('feedback').innerText = "✅ Excellent work!";
            document.getElementById('feedback').className = 'feedback correct-fb';
        } else {
            selectedBtn.classList.add('wrong');
            allBtns[qData.answer].classList.add('blink-green');
            document.getElementById('feedback').innerText = "❌ Incorrect. The right answer is blinking in green.";
            document.getElementById('feedback').className = 'feedback wrong-fb';
        }
        
        updateScore();
        document.getElementById('next-btn').style.display = 'inline-block';
    }

    function nextQuestion() {
        currentQ++;
        if (currentQ < questions.length) {
            loadQuestion();
        } else {
            showFinalScreen();
        }
    }

    function updateScore() {
        document.getElementById('score-display').innerText = `${score}/${questions.length}`;
    }

    function showFinalScreen() {
        const area = document.getElementById('quiz-area');
        let message = score === questions.length ? "🏆 Perfect Score! You are ready for EC3!" : 
                      score >= 7 ? "🌟 Great job! You know your orientation facts." :
                      "📚 Keep studying the orientation materials!";
                      
        area.innerHTML = `
            <div class="final-screen">
                <h2>Quiz Completed!</h2>
                <p style="font-size: 28px; margin: 20px 0; font-weight: bold;">You scored <span style="color: #2ecc71;">${score}</span> out of <span style="color: #e74c3c;">${questions.length}</span></p>
                <p style="font-size: 20px; color: #555; margin-bottom: 30px;">${message}</p>
                
                <div style="display: flex; justify-content: center; gap: 20px; margin-top: 30px;">
                    <button class="finish-btn" onclick="resetQuiz()">✅ Finish & Restart</button>
                    <button class="restart-btn" onclick="resetQuiz()">🔄 Restart Quiz</button>
                </div>
            </div>
        `;
    }

    function resetQuiz() {
        currentQ = 0;
        score = 0;
        answered = false;

        const area = document.getElementById('quiz-area');
        area.innerHTML = `
            <div id="question-text"></div>
            <div id="options-container"></div>
            <div class="feedback" id="feedback"></div>
            <div class="bottom-buttons">
                <button class="restart-btn" id="restart-btn" onclick="resetQuiz()">🔄 Refresh</button>
                <button class="finish-btn" id="finish-btn" onclick="showFinalScreen()">✅ Finish</button>
                <button class="next-btn" id="next-btn" onclick="nextQuestion()">Next ➔</button>
            </div>
        `;
        loadQuestion();
    }

    // Initialize the quiz
    loadQuestion();
</script>
</body>
</html>
"""

# Files inside an iframe cannot load through paths from the Streamlit app.
# Convert relative image references to embedded data URLs so they appear.
import re

script_dir = os.path.dirname(os.path.abspath(__file__))


def embed_local_image(match):
    quote = match.group(1)
    image_path = match.group(2)

    if image_path.startswith(("data:", "http://", "https://", "//")):
        return match.group(0)

    clean_path = image_path.split("?", 1)[0].split("#", 1)[0]
    local_path = os.path.normpath(os.path.join(script_dir, clean_path.lstrip("/\\")))

    if not os.path.isfile(local_path):
        return match.group(0)

    mime_type = mimetypes.guess_type(local_path)[0] or "application/octet-stream"
    with open(local_path, "rb") as image_file:
        encoded = base64.b64encode(image_file.read()).decode("ascii")

    data_url = f"data:{mime_type};base64,{encoded}"
    return f"src={quote}{data_url}{quote}"


# Embed images used in <img src="..."> elements.
quiz_html = re.sub(r"src=(['\"])(.*?)\1", embed_local_image, quiz_html)

# Render the HTML component in Streamlit
components.html(quiz_html, height=850, scrolling=True)
