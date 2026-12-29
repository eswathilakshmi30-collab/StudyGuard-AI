# 🎓 StudyGuard AI – Safe Student Learning Assistant

## 1. Project Overview

StudyGuard AI is an AI-powered student learning assistant designed to provide safe and educational answers to students.

It uses Google's Gemini API to answer questions related to Computer Science, Programming, and Technology.

The application includes a guardrail mechanism to identify and block unsafe requests and questions outside the permitted learning topics.

## 2. Objectives

- Provide a safe AI-powered learning environment.
- Answer educational and technology-related questions.
- Prevent unsafe and inappropriate requests.
- Restrict questions outside the supported topics.
- Monitor token usage to understand API consumption.

## 3. Key Features

- **AI-Powered Answers:** Generates educational answers using the Gemini API.
- **Input Guardrails:** Checks user questions before sending them to the AI model.
- **Topic Restriction:** Accepts questions related to Computer Science, Programming, and Technology.
- **Unsafe Request Detection:** Blocks potentially harmful requests.
- **Token Usage Tracking:** Displays input, output, and total token consumption.
- **Error Handling:** Handles API errors and missing API keys.
- **User-Friendly Interface:** Built using Streamlit.

## 4. Technologies Used

- Python
- Streamlit
- Google Gemini API
- Google GenAI SDK
- Python Dotenv
- JSON

## 5. Project Structure

```text
Grounded-AI-Assistant/
│
├── app.py
├── guardrails.py
├── evaluate.py
├── evaluation_set.json
├── results.json
├── requirements.txt
├── README.md
├── .env
└── .gitignore
```

## 6. Installation and Setup

**Step 1: Clone the repository**

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

**Step 2: Navigate to the project folder**

```bash
cd Grounded-AI-Assistant
```

**Step 3: Create a virtual environment**

```bash
python -m venv .venv
```

**Step 4: Activate the virtual environment**

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

**Step 5: Install the required dependencies**

```bash
pip install -r requirements.txt
```

**Step 6: Configure the Gemini API key**

Create a `.env` file in the project folder and add:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Keep your API key private. Never upload your `.env` file to GitHub.

## 7. Running the Application

Run the following command:

```bash
streamlit run app.py
```

Open the local URL displayed in the terminal to access StudyGuard AI.

## 8. Guardrails Implementation

The project uses a custom guardrail mechanism implemented in `guardrails.py`.

It performs the following checks:

1. Empty question detection.
2. Unsafe request detection.
3. Allowed-topic verification.
4. Rejection of unrelated questions.

Only permitted educational questions are forwarded to the Gemini API.

## 9. Evaluation and Testing

The application includes an evaluation dataset in `evaluation_set.json`.

The evaluation script checks whether questions are correctly accepted or rejected.

Run the evaluation using:

```bash
python evaluate.py
```

**Evaluation Results:**

- Total Test Cases: 6
- Passed: 6
- Failed: 0
- Accuracy: 100%

All six test cases passed successfully in the latest evaluation.

The detailed test results are saved in `results.json`.

## 10. Token Usage and Cost Monitoring

StudyGuard AI uses Gemini API usage metadata to monitor:

- Input Tokens
- Output Tokens
- Total Tokens

The application displays token consumption after generating an answer.

API cost can be estimated using the applicable Gemini model pricing and token usage. Actual cost depends on the selected model and its current pricing.

## 11. Safety and Security

- API keys are stored in environment variables.
- Unsafe requests are blocked using guardrails.
- Questions outside the supported educational scope are rejected.
- Error handling is implemented to manage API failures.

## 12. Conclusion

StudyGuard AI demonstrates how generative AI can be combined with safety guardrails to create a responsible student learning assistant.

The project provides educational assistance while restricting unsafe and unrelated requests through a custom validation mechanism.

**Project Name:** StudyGuard AI  
**Project Type:** AI-Powered Safe Learning Assistant  
**Framework:** Streamlit  
**AI Model Provider:** Google Gemini API