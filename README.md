# AI Study Notes Generator

A Streamlit-based web application that generates structured study notes using Google Gemini AI. The application allows users to input a topic and receive well-organized notes tailored to different levels of detail.

Features
Generate study notes for any topic
Multiple detail levels:
Brief (quick revision)
Standard (balanced explanation)
In-depth (exam preparation)
Structured output with clearly defined sections
Minimal and clean user interface
Download generated notes as a text file
Secure API key handling using session state
Technology Stack
Python
Streamlit
Google Generative AI (Gemini API)
Project Structure
├── app.py
├── README.md
Installation
Clone the repository:
git clone https://github.com/rajpootvansh406/AI-Notes-Generator.git
cd AI-Notes-Generator
Install dependencies:
pip install streamlit google-generativeai
Run the application:
streamlit run app.py
Usage
Enter your Gemini API key
Provide a topic
Select the desired level of detail
Click "Generate Notes"
Download the generated notes if required
How It Works

The application constructs a structured prompt based on the selected topic and detail level. This prompt is sent to the Gemini model, which returns formatted notes. The output is displayed using Markdown for readability.

Prompt Structure

The generated notes follow a consistent format:

Simple Explanation
Key Points
Examples
Important Questions
Summary
Configuration

You can modify the application by editing:

The build_prompt function for prompt customization
The model configuration (e.g., changing gemini-2.5-flash)
UI styling within the CSS section
Notes
An active internet connection is required
Output quality depends on the AI model
The API key is stored only during the active session
License

This project is open-source and available for general use.

Future Improvements
Export notes as PDF
Save user history
Add authentication
Multi-language support
UI theme customization

If you want, I can also:

add a requirements.txt
add GitHub badges
or make this ready for deployment on Streamlit Cloud



