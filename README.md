# 🧮 AI Math Solver

### An AI-Powered Mathematics Solving and Learning System

AI Math Solver is an AI-assisted mathematics solving system that accepts mathematical problems through **text or image input** and provides clear, teacher-style, step-by-step solutions.

Unlike a traditional calculator that only returns the final answer, this system focuses on helping students understand the mathematical solving process through detailed explanations, symbolic computation, and solution verification.

---

## ✨ Key Features

- **Text-Based Problem Solving:** Enter mathematical equations and expressions directly.
- **Image-Based Problem Solving:** Upload mathematical images and extract expressions using Gemini-based OCR.
- **Multiple Mathematical Categories:** Supports linear equations, quadratic equations, cubic equations, differentiation, and integration.
- **Step-by-Step Explanations:** Generates teacher-style explanations to help students understand each solving step.
- **Concept Detection:** Identifies the mathematical concept of the given problem.
- **Difficulty Detection:** Estimates the problem difficulty (Easy, Medium, or Hard).
- **Semantic Cache:** Searches for similar previously solved problems to reduce repeated computation.
- **Symbolic Mathematics:** Uses SymPy for mathematical computation and equation solving.
- **AI Fallback:** Uses Google Gemini when conventional mathematical solvers cannot provide a suitable solution.
- **Solution Verification:** Provides verification information for solved mathematical problems.
- **Problem History:** Keeps track of previously solved problems.

---

## 🏗️ System Architecture

The system follows a layered processing pipeline:

```text
          Text Input / Image Input
                    |
                    v
          Image Preprocessing
             (Image Only)
                    |
                    v
               Math OCR
             (Gemini OCR)
                    |
                    v
        Math Extraction & Normalization
                    |
                    v
           Concept Detection
                    |
                    v
           Difficulty Detection
                    |
                    v
              Semantic Cache
               /         \
           Cache Hit    Cache Miss
              |             |
              |             v
              |        Native Solver
              |             |
              |             v
              |            SymPy
              |             |
              |       If Not Solved
              |             |
              |             v
              |        LLM Fallback
              |             |
              \_____________/
                    |
                    v
             Step Generator
              (Teacher Style)
                    |
                    v
             Verification
                    |
                    v
              Final Answer
                    |
                    v
             Streamlit UI
```

---

## 🧮 Supported Mathematical Operations

| Category | Example Input | Expected Result |
|---|---|---|
| Linear Equation | `2*x + 5 = 15` | `x = 5` |
| Quadratic Equation | `x^2 - 5*x + 6 = 0` | `x = 2, 3` |
| Cubic Equation | `x^3 - 6*x^2 + 11*x - 6 = 0` | `x = 1, 2, 3` |
| System of Equations | `3*x + 2*y = 7` | Symbolic solution |
| Differentiation | `diff(sin(x^2), x)` | `2*x*cos(x^2)` |
| Integration | `integrate(2*x*cos(x^2), x)` | `sin(x^2) + C` |

---

## 🔄 How It Works

1. **Input:** The user enters a mathematical problem using text or uploads an image.
2. **Image Processing:** Image input goes through preprocessing and mathematical OCR.
3. **Math Extraction:** The mathematical expression is extracted and converted into a normalized format.
4. **Concept Detection:** The system identifies the mathematical category.
5. **Difficulty Detection:** The system estimates the difficulty level.
6. **Semantic Cache:** The system checks whether a similar problem has already been solved.
7. **Solver Execution:** If there is a cache miss, the system attempts solving through dedicated mathematical logic and SymPy.
8. **LLM Fallback:** Google Gemini is used when the conventional solving path is insufficient.
9. **Step Generation:** The system generates teacher-style, step-by-step explanations.
10. **Verification:** The solution is checked where supported.
11. **Result Display:** The final answer and explanation are presented through the Streamlit interface.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main backend programming language |
| Streamlit | Interactive frontend and web interface |
| SymPy | Symbolic mathematics and equation solving |
| Google Gemini | Mathematical OCR and LLM fallback |
| FAISS | Semantic similarity search |
| SQLite | Cache storage |
| Tesseract OCR | Tested for mathematical image recognition |
| Git & GitHub | Version control and project management |

---

## 🖥️ User Interface

The application provides a modern, dashboard-style interface with the following sections:

- Home
- Text Input
- Image Input
- Analysis
- Step-by-Step Solution
- Final Answer
- Problem History
- Settings
- About

The interface displays the detected mathematical concept, difficulty level, solver engine, verification status, and detailed solution steps.

---

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone <YOUR_REPOSITORY_URL>
```

### 2. Navigate to the Project Directory

```bash
cd AI-Math-Solver
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / macOS:**
```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure API Credentials

Configure your Google Gemini API key using the environment variable expected by the application.

For example, if your application uses `GEMINI_API_KEY`:

```env
GEMINI_API_KEY=your_api_key_here
```

Do not upload your actual API key to GitHub.

### 6. Run the Application

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal to access the application.

> Note: The entry-point filename and environment variable should match your actual project configuration.

---

## ⚠️ Current Limitations

- Full natural-language mathematics understanding is still under development.
- Image OCR currently depends on an external Gemini-based service.
- Local Tesseract OCR is not sufficiently reliable for complex mathematical notation.
- Some advanced mathematical categories do not yet have dedicated native solvers.
- Some step generators still use general explanatory text rather than fully dynamic derivations.
- The current version is a working prototype and requires further testing before production deployment.

---

## 🔮 Future Improvements

- Complete natural-language mathematical question understanding.
- Improve handwritten and printed mathematical OCR.
- Add more mathematical solvers and step generators.
- Improve the accuracy and mathematical consistency of generated explanations.
- Expand the semantic cache with more solved examples.
- Improve error handling and input validation.
- Deploy the application for public access.

---

## 👥 Team Members & Contributions

### 1. Moim Ur Rahman Saki
- Gemini OCR integration and image-input pipeline.
- Mathematical parsing and normalization.
- Differentiation solver and step generation.
- Backend integration, debugging, and testing.

### 2. Rownok Raisa Anonna
- Semantic cache and similarity search.
- SymPy solving integration.
- Integration solver and step generation.
- LLM fallback integration.
- Frontend development and testing.

**Both members:** Streamlit integration, end-to-end testing, debugging, and project documentation.

---

## 📌 Project Status

**Working Prototype / Current Demo Version**

AI Math Solver demonstrates how symbolic mathematics, semantic retrieval, and AI-based reasoning can work together to create an educational mathematics-solving system.

---

### AI Math Solver
**Solve • Learn • Understand • Excel**
