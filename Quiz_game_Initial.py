import streamlit as st
import streamlit.components.v1 as components

# Set page configuration
st.set_page_config(page_title="EC3 Block 1 Orientation Quiz", layout="wide")

# Hide Streamlit's default hamburger menu and footer for a cleaner app look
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

    .question-text {
        font-size: 24px;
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

    /* Correct Answer (Turns Solid Green when clicked correctly) */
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

    .next-btn {
        display: none;
        margin-top: 20px;
        padding: 15px 30px;
        background-color: #3498db;
        color: white;
        border: none;
        border-radius: 8px;
        font-size: 18px;
        cursor: pointer;
        font-weight: bold;
    }
    .next-btn:hover {
        background-color: #2980b9;
    }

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
    <div class="question-text" id="question-text"></div>
    <div id="options-container"></div>
    <div class="feedback" id="feedback"></div>
    <button class="next-btn" id="next-btn" onclick="nextQuestion()">Next Question ➔</button>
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
        document.getElementById('question-text').innerText = `Question ${currentQ + 1}: ${qData.q}`;
        document.getElementById('feedback').innerText = '';
        document.getElementById('feedback').className = 'feedback';
        document.getElementById('next-btn').style.display = 'none';
        
        const optContainer = document.getElementById('options-container');
        optContainer.innerHTML = '';
        
        qData.options.forEach((opt, index) => {
            const btn = document.createElement('button');
            btn.className = 'option-btn';
            btn.innerText = opt;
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
        
        // Disable all buttons
        allBtns.forEach(btn => btn.disabled = true);

        if (selectedIndex === qData.answer) {
            // Correct answer: turns solid green
            selectedBtn.classList.add('correct');
            score++;
            document.getElementById('feedback').innerText = "✅ Excellent work!";
            document.getElementById('feedback').className = 'feedback correct-fb';
        } else {
            // Wrong answer: selected turns red, right answer turns green and blinks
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
                <p style="font-size: 24px; margin: 20px 0;">You scored <b>${score}</b> out of <b>${questions.length}</b></p>
                <p style="font-size: 20px; color: #555;">${message}</p>
                <button class="next-btn" style="display: inline-block; margin-top: 30px;" onclick="location.reload()">Restart Quiz</button>
            </div>
        `;
    }

    // Initialize the quiz
    loadQuestion();
</script>
</body>
</html>
"""

# Render the HTML component in Streamlit
components.html(quiz_html, height=800, scrolling=True)