# TVS Credit Secure: AI-Powered Loan Application System Integrated with advanced face-deduplication method

 
<!-- **Note:** Replace with a GIF of your project in action! -->

This project is a full-stack web application developed for the Finals of the TVS Credit EPIC Hackathon. It provides a secure, modern, and user-friendly system for loan applications, featuring advanced AI-powered identity verification to combat fraud.

---

## 🌟 Key Features

*   **End-to-End User Journey:** A complete, multi-page user flow from a branded landing page to a multi-step registration form and final AI verification.
*   **AI-Powered Face Deduplication:** Prevents a single individual from creating multiple accounts by comparing facial biometrics against the existing user database.
*   **Advanced Liveness Detection:** Employs real-time blink detection (using Eye Aspect Ratio) to ensure the user is a live person, effectively preventing spoofing attacks from photos or videos.
*   **Professional, Branded UI:** The user interface is meticulously designed to match the professional branding and color scheme of the official TVS Credit website.
*   **Robust Backend API:** Built with Python and Flask, providing a scalable and secure API for all frontend operations.

---

## 🛠️ Technology Stack

| Layer      | Technologies & Libraries                                      |
|------------|---------------------------------------------------------------|
| **Frontend** | `HTML5`, `CSS3` (Flexbox, Grid), `Vanilla JavaScript` (ES6+)    |
| **Backend**  | `Python 3.9+`, `Flask`, `Flask-CORS`                          |
| **AI / ML**  | `OpenCV`, `dlib`, `face_recognition`, `scikit-learn`, `NumPy` |
| **Database** | File-based `pickle` for storing face embeddings               |

---

## 🚀 Getting Started

Follow these instructions to get the project running on your local machine.

### Prerequisites

*   Python 3.9 or higher
*   `pip` (Python package installer)
*   **For macOS users:** [Homebrew](https://brew.sh/) package manager
*   `git` for cloning the repository

### Installation & Setup

1.  **Clone the Repository**
    ```
    git clone [Your-GitHub-Repository-URL]
    cd [Your-Project-Directory-Name]
    ```

2.  **Set Up the Backend**
    *   Navigate to the backend directory:
        ```
        cd backend
        ```
    *   Create and activate a Python virtual environment:
        ```
        python3 -m venv venv
        source venv/bin/activate
        ```
        *(On Windows, use `venv\Scripts\activate`)*

    *   Upgrade `pip` and install dependencies:
        ```
        python3 -m pip install --upgrade pip
        pip install -r requirements.txt
        ```
    *   **Crucial Step for macOS:** Install `dlib`'s native dependencies using Homebrew. This is required to compile `dlib` successfully.
        ```
        brew install cmake libpng
        ```
    *   Download the pre-trained facial landmark model:
        *   Download `shape_predictor_68_face_landmarks.dat.bz2` from the [dlib website](http://dlib.net/files/shape_predictor_68_face_landmarks.dat.bz2).
        *   Unzip it to get `shape_predictor_68_face_landmarks.dat`.
        *   Place this file inside the `backend/` directory.

3.  **Start the Backend Server**
    *   In the `backend` directory with your virtual environment active, run:
        ```
        python3 app.py
        ```
    *   The backend will now be running on `http://127.0.0.1:5000`. Keep this terminal open.

4.  **Set Up and Start the Frontend**
    *   Open a **new terminal window**.
    *   Navigate to the frontend directory:
        ```
        cd frontend
        ```
    *   (Optional) Create and activate a separate virtual environment.
    *   Install the required package:
        ```
        pip install Flask
        ```
    *   Start the frontend server:
        ```
        python3 app.py
        ```
    *   The frontend will now be running on `http://127.0.0.1:5001`.

5.  **Access the Application**
    *   Open your web browser and go to:
        **`http://127.0.0.1:5001`**

---

## ⚙️ How It Works

### AI Face Deduplication Pipeline

1.  **Detection:** When an image is captured, a Haar Cascade or MTCNN model detects the location of the face.
2.  **Feature Extraction:** A deep learning model (based on ResNet) processes the face and generates a **128-dimension vector** (a face embedding) that mathematically represents its unique features.
3.  **Comparison:** This new embedding is compared against all existing embeddings in the `face_database.pkl` file using **Cosine Similarity**.
4.  **Decision:**
    *   If the similarity score is **above the 75% threshold**, the system flags the user as a **duplicate**.
    *   If the score is below the threshold for all entries, the user is considered new.

### Liveness Detection

1.  **Landmark Detection:** The 68-point facial landmark model is used to locate the user's eyes.
2.  **Eye Aspect Ratio (EAR):** The system calculates the EAR in real-time. A sudden dip in the EAR value signifies a blink.
3.  **Verification:** A successful blink is required to pass the liveness check, proving the user is not a static photo.

---

## 🔧 Configuration

*   **Similarity Threshold:** To make the face matching stricter or more lenient, modify the `self.similarity_threshold` value in `backend/face_processor.py`. The default is `0.75`.
*   **Database Location:** The face database is stored as `backend/database/face_database.pkl`. To start fresh, simply delete this file.

## 🤝 Contributing

This project was developed for the TVS Credit EPIC Hackathon. Contributions, issues, and feature requests are welcome.

---

Developed with ❤️ by **Team Heckerz**.
