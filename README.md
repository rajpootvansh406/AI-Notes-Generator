# AI Study Notes Generator

A Streamlit-based web application that generates structured study notes using Google Gemini AI. The app allows users to input a topic and receive well-organized notes tailored to different levels of detail.

Features
Generate study notes for any topic
Multiple detail levels:
Brief (quick revision)
Standard (balanced explanation)
In-depth (exam preparation)
Structured output with clear sections
Simple and minimal user interface
Download generated notes as a text file
Secure API key input using session state
Technology Stack
Python
Streamlit
Google Generative AI (Gemini API)
Project Structure
├── app.py
├── README.md
Installation
Clone the repository:
git clone https://github.com/your-username/ai-study-notes.git
cd ai-study-notes
Install dependencies:
pip install streamlit google-generativeai
Run the application:
streamlit run app.py
Usage
Enter your Gemini API key
Provide a topic
Select the desired level of detail
Click "Generate Notes"
Download the generated notes if needed
How It Works

The application constructs a structured prompt based on user input and sends it to the Gemini model. The response is formatted using Markdown and displayed in the interface.

Prompt Structure

The generated notes follow a consistent structure:

Simple Explanation
Key Points
Examples
Important Questions
Summary
Configuration

You can modify:

The prompt logic in the build_prompt function
The model configuration (e.g., switching from gemini-2.5-flash)
UI styling within the CSS block
Notes
An active internet connection is required
Output quality depends on the AI model response
API key is stored only during the session
License

This project is open-source and available for general use.

Future Improvements
Export notes as PDF
Save user history
Add authentication
Multi-language support
UI theme customization

If you want, I can also make:

a stricter industry-style README (like top GitHub repos)
deployment instructions (Streamlit Cloud)
badges and versioning setup
