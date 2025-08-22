# 🌟 Daily Wisdom Collector

The **Daily Wisdom Collector** is an AI-enhanced Streamlit web application designed to crowdsource, preserve, and share cultural and philosophical wisdom from across India. It provides a user-friendly platform for people to contribute quotes, proverbs, and thoughts in their native languages, complete with images.

This project aims to build a rich, multilingual, and multimodal corpus of Indian cultural knowledge, making it accessible to everyone while leveraging modern AI to enhance the user experience.

---

## ✨ Features

- **✍️ Easy Submission:** A simple, clean interface for uploading images and transcribing wisdom text.
- **🖼️ Multimodal Corpus:** Collects both text and corresponding images, creating a valuable dataset for vision and language models.
- **🇮🇳 Multilingual Support:** Supports a wide range of Indian languages, fostering linguistic diversity.
- **🧠 AI-Powered Assistance:**
    - **OCR (Optical Character Recognition):** Automatically extracts text from uploaded images using Tesseract to speed up submissions.
    - **Language Detection:** Intelligently identifies the language of the submitted text using `langdetect`.
    - **AI Summarization via API:** Uses **Google Gemma** via the Hugging Face Inference API to suggest simplified or summarized versions of the wisdom.
- **📖 Interactive Browsing:** A gallery to explore, filter, and search the entire collection of wisdom.
- **📊 Live Statistics:** A dashboard with interactive charts (powered by Plotly) to visualize the diversity and growth of the collection.
- **⚡ Offline-First Design:** Core data is stored in a local SQLite database, making the app resilient and fast.
- **Modular & Scalable:** Built with a clean, modular architecture for easy maintenance and future expansion.

---

## 🛠️ Tech Stack

- **Framework:** [Streamlit](https://streamlit.io/)
- **Language:** Python 3.9+
- **Database:** SQLite
- **AI / ML:**
    - **LLM:** [Google Gemma](https://ai.google/gemma/) (via [Hugging Face API](https://huggingface.co/inference-api))
    - **OCR:** Tesseract
    - **NLP:** `langdetect`
- **Data Visualization:** Plotly, Pandas
- **Core Libraries:** Pillow, requests

---

## 🚀 Getting Started

Follow these instructions to set up and run the project on your local machine.

### 1. Prerequisites

- **Python 3.9 or higher**
- **Tesseract OCR Engine:** You must have Tesseract installed on your system.
    - **Windows:** Download and run the installer from [Tesseract at UB Mannheim](https://github.com/UB-Mannheim/tesseract/wiki). Make sure to add the installation directory to your system's PATH.
    - **macOS:** `brew install tesseract`
    - **Linux (Ubuntu):** `sudo apt-get install tesseract-ocr`
- **Hugging Face API Token:**
    - Create a free account on [huggingface.co](https://huggingface.co).
    - Go to your **Settings -> Access Tokens** and create a new token with "read" permissions.
    - This token will be used to authenticate with the Inference API.

### 2. Installation

1.  **Clone the repository:**
    ```
    git clone https://github.com/your-username/daily-wisdom-collector.git
    cd daily-wisdom-collector
    ```

2.  **Create a virtual environment (recommended):**
    ```
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    ```

3.  **Install the required Python packages:**
    ```
    pip install -r requirements.txt
    ```

4.  **Set up your Hugging Face API Token:**
    It is strongly recommended to set your API token as an environment variable to keep it secure.
    - **Linux/macOS:**
      ```
      export HUGGING_FACE_HUB_TOKEN="hf_YourApiTokenHere"
      ```
    - **Windows (Command Prompt):**
      ```
      set HUGGING_FACE_HUB_TOKEN="hf_YourApiTokenHere"
      ```
    *Alternatively, you can create a `.env` file in the project root and the app will load it.*

### 3. Running the Application

1.  **Launch the Streamlit app:**
    ```
    streamlit run app.py
    ```

2.  Open your web browser and navigate to **`http://localhost:8501`**.

---




## 🙌 How to Contribute

Contributions are welcome! Whether it's adding a new feature, improving the AI models, or fixing a bug, please feel free to make a pull request.

1.  **Fork the repository.**
2.  **Create a new branch:** `git checkout -b feature/YourFeatureName`
3.  **Make your changes.**
4.  **Commit your changes:** `git commit -m 'Add some amazing feature'`
5.  **Push to the branch:** `git push origin feature/YourFeatureName`
6.  **Open a Pull Request.**





