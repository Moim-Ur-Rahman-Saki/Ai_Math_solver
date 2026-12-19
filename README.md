# 🧮 AI Math Solver
### An AI-Powered Mathematics Solving and Learning System

AI Math Solver is an intelligent, AI-assisted mathematics solving and learning platform designed to solve mathematical problems from both **text and image inputs**.

The system combines symbolic computation, mathematical problem detection, semantic similarity search, OCR technology, and Large Language Models (LLMs) to provide structured, teacher-style, step-by-step mathematical solutions.

Unlike traditional calculators that only display the final answer, AI Math Solver focuses on explaining the complete solving process so that students can understand the underlying mathematical concepts.

---

## ✨ Key Features

### 1. Multiple Input Methods
- **Text Input:** Directly enter mathematical equations and expressions.
- **Image Input:** Upload images containing handwritten or printed mathematical problems.
- Extract mathematical expressions from images and convert them into a normalized mathematical format.

### 2. Mathematical Concept Detection
Automatically identifies the mathematical category of the submitted problem, such as:
- Linear Equation
- Quadratic Equation
- Cubic Equation
- System of Equations
- Differentiation
- Integration

### 3. Difficulty Detection
Analyzes the mathematical problem and estimates its difficulty level:
- Easy
- Medium
- Hard

### 4. Semantic Cache
- Checks whether a similar mathematical problem has already been solved.
- Uses semantic similarity search to retrieve previously stored solutions.
- Reduces repeated mathematical computation when a suitable cached solution is available.

### 5. Multiple Solver Strategies
- Dedicated mathematical solving logic for supported problem categories.
- SymPy integration for symbolic mathematical computation.
- Google Gemini as an LLM fallback when conventional mathematical solvers are insufficient.

### 6. Step-by-Step Solution Generation
- Generates teacher-style explanations.
- Breaks mathematical problems into understandable steps.
- Displays the mathematical operations involved in reaching the final answer.

### 7. Solution Verification
- Provides verification information after solving.
- Uses symbolic computation to support mathematical validation.

### 8. Interactive Dashboard
- Modern Streamlit-based interface.
- Problem analysis and solver information.
- Expandable step-by-step solution sections.
- Highlighted final answer.
- Problem-solving history and statistics.

---

## 🏗️ System Architecture

The application follows a layered architecture that combines mathematical processing, semantic retrieval, symbolic computation, and AI-based reasoning.

### Overall Architecture

```text
                 USER INPUT
                     |
             -----------------
             |               |
         TEXT INPUT      IMAGE INPUT
             |               |
             |        IMAGE PREPROCESSING
             |               |
             |           MATH OCR
             |               |
             |               |
             ------    -------
                  |    |
            MATH EXTRACTION
                    |
           NORMALIZATION
                    |
                    v
           CONCEPT DETECTION
                    |
                    v
          DIFFICULTY DETECTION
                    |
                    v
              SEMANTIC CACHE
               /          \
          CACHE HIT     CACHE MISS
              |             |
              |             v
              |       NATIVE SOLVER
              |             |
              |             v
              |           SYMPY
              |             |
              |       IF INSUFFICIENT
              |             |
              |             v
              |        LLM FALLBACK
              |             |
              |             |
              ------  -------
                    |
                    v
             STEP GENERATOR
                    |
                    v
              VERIFICATION
                    |
                    v
              STREAMLIT UI
                    |
                    v
              FINAL ANSWER
                    |
                    v
              PROBLEM HISTORY
```

### Architecture Components

**1. Input Processing**

The system accepts mathematical problems through two different input paths:

- Text input: Mathematical expressions are directly submitted.
- Image input: Mathematical images are processed through image preprocessing and OCR.

**2. Image Preprocessing**

Before mathematical OCR, the image-processing stage prepares the uploaded image. The planned preprocessing operations include:

- Image rotation
- Cropping
- Noise reduction
- Image enhancement

**3. Mathematical OCR Engine**

The OCR component extracts mathematical expressions from handwritten and printed images.

Google Gemini is used for mathematical OCR in the current prototype because local Tesseract OCR was not sufficiently reliable for complex mathematical notation.

**4. Mathematical Extraction and Normalization**

The extracted or directly entered mathematical expression is converted into a normalized representation suitable for mathematical processing.

Examples:

| Mathematical Expression | Normalized Representation |
|---|---|
| 2x | `2*x` |
| x² | `x^2` |
| d/dx(...) | `diff(..., x)` |
| ∫f(x)dx | `integrate(f(x), x)` |

**5. Concept and Difficulty Detection**

The system identifies the mathematical concept and estimates the difficulty level of the submitted problem.

**6. Semantic Cache**

The normalized problem is checked against previously stored mathematical problems using semantic similarity search.

- Cache Hit: A suitable previously solved solution is retrieved.
- Cache Miss: The problem continues to the mathematical solver pipeline.

**7. Mathematical Solver Engine**

When a suitable cached solution is unavailable, the system attempts to solve the problem through its mathematical solving pipeline.

- Native Solver: Dedicated solving logic for supported mathematical categories.
- SymPy: Symbolic mathematics and equation-solving fallback.
- LLM Fallback: Google Gemini is used when the conventional solving path is insufficient.

**8. Step Generator**

After solving, the system generates structured mathematical explanations in a teacher-style format.

**9. Verification and Result Display**

The solution and verification information are prepared and displayed through the Streamlit frontend.

---

## 🧮 Supported Mathematical Operations

The current prototype demonstrates several mathematical categories.

### 1. Linear Equations

Solves basic linear equations.

**Example:**

Input:
```text
2*x + 5 = 15
```

Step-by-step solution:
```text
Step 1: Original equation: 2x + 5 = 15

Step 2: Subtract 5 from both sides.

Step 3: 2x = 10

Step 4: Divide both sides by 2.

Step 5: x = 5
```

Final Answer:
```text
x = 5
```

### 2. Quadratic Equations

Solves quadratic equations using mathematical solving logic and the quadratic formula.

**Example:**

Input:
```text
x^2 - 5*x + 6 = 0
```

Step-by-step solution:
```text
Step 1: Identify the coefficients.

a = 1
b = -5
c = 6

Step 2: Calculate the discriminant.

Δ = b² - 4ac

Δ = (-5)² - 4(1)(6)

Δ = 1

Step 3: Apply the quadratic formula.

x = (-b ± √Δ) / 2a

Step 4: Calculate the roots.

x = 3 and x = 2
```

Final Answer:
```text
x = 3, x = 2
```

### 3. Cubic Equations

Supports cubic equation solving.

**Example:**

Input:
```text
x^3 - 6*x^2 + 11*x - 6 = 0
```

Final Answer:
```text
x = 1, 2, 3
```

### 4. System of Equations

Supports symbolic solving of multiple equations with multiple variables.

**Example:**

Input:
```text
3*x + 2*y = 7
5*x - y = 9
```

The symbolic solving pipeline is used to obtain the values of the unknown variables.

### 5. Differentiation

Supports differentiation of mathematical expressions.

**Example 1:**

Input:
```text
diff(x^4 + 5, x)
```

Final Answer:
```text
4*x^3
```

**Example 2:**

Input:
```text
diff(sin(x^2), x)
```

Step-by-step solution:
```text
Step 1: Given function:

f(x) = sin(x²)

Step 2: Apply the Chain Rule.

Let u = x².

Step 3: Differentiate the expression.

f'(x) = 2x cos(x²)
```

Final Answer:
```text
2*x*cos(x^2)
```

### 6. Integration

Supports symbolic integration and substitution-based integration examples.

**Example:**

Input:
```text
integrate(2*x*cos(x^2), x)
```

Step-by-step solution:
```text
Step 1: Given integral:

∫ 2x cos(x²) dx

Step 2: Apply substitution.

Let u = x².

Step 3: Differentiate.

du = 2x dx

Step 4: Rewrite the integral.

∫ cos(u) du

Step 5: Integrate.

sin(u)

Step 6: Substitute back.

sin(x²)

Step 7: Add the integration constant.

sin(x²) + C
```

Final Answer:
```text
sin(x^2) + C
```

---

## 🧠 Semantic Cache and Similarity Search

Semantic caching is an important part of the system architecture.

Instead of solving every mathematical problem from scratch, the system checks whether a similar problem has already been solved.

### How Semantic Cache Works

1. Receive a mathematical problem.
2. Normalize the mathematical expression.
3. Generate a normalized cache key.
4. Perform similarity lookup against stored problems.
5. Check whether a suitable matching solution exists.
6. If a cache hit occurs, retrieve the stored solution.
7. If a cache miss occurs, continue to the mathematical solver pipeline.

**Technologies involved:**
- FAISS / Similarity Engine
- SQLite / Cache Storage

The main purpose is to reduce repeated computation and improve efficiency as the collection of solved problems grows.

---

## 🤖 AI and Mathematical Solving Strategy

The system uses a hybrid solving approach rather than depending entirely on an LLM.

### Layered Solver Strategy

| Solver Component | Responsibility |
|---|---|
| Native Solver | Attempts supported mathematical problems using dedicated solving logic |
| SymPy | Performs symbolic mathematical computation and solving |
| Google Gemini | Provides an AI-based fallback when conventional solving is insufficient |
| Step Generator | Produces teacher-style mathematical explanations |

This approach combines conventional mathematical computation with AI-based reasoning.

---

## 📷 Mathematical OCR

Image-based mathematical input is handled through an OCR pipeline.

The system aims to recognize both handwritten and printed mathematical expressions.

### OCR Processing Flow

```text
Mathematical Image
       |
       v
Image Preprocessing
       |
       v
Mathematical OCR
       |
       v
Expression Extraction
       |
       v
Mathematical Normalization
       |
       v
Mathematical Solver
```

**OCR Technology:**
- Google Gemini
- Tesseract OCR (tested)

Gemini-based OCR is used in the current prototype because mathematical expressions containing powers, derivatives, integrals, and complex notation were not reliably recognized by local Tesseract OCR.

---

## 🖥️ User Interface

The application is developed using Streamlit with a modern dashboard-style interface.

### Main Interface Sections

**1. Home Page**
- Application branding.
- Navigation menu.
- Quick example mathematical problems.

**2. Problem Input**
- Text Input tab.
- Image Input tab.
- Mathematical problem submission.
- Solve button.

**3. Analysis Section**

Displays information about:
- Detected mathematical concept.
- Estimated difficulty.
- Solver engine.
- Verification status.

**4. Step-by-Step Solution**

Displays the mathematical solving process through expandable solution steps.

**5. Final Answer**

Highlights the final mathematical result separately from the explanation.

**6. Problem History**

Displays previously solved mathematical problems and project statistics.

**7. Settings and About**

Provides additional application navigation and information.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main backend programming language |
| Streamlit | Frontend and interactive web interface |
| SymPy | Symbolic mathematics and equation solving |
| Google Gemini | Mathematical OCR and LLM fallback |
| FAISS | Semantic similarity search |
| SQLite | Semantic cache storage |
| Tesseract OCR | Local OCR experimentation |
| Git & GitHub | Version control |

---

## 🔄 Complete Processing Workflow

The complete processing pipeline can be summarized as follows:

```text
1. User submits mathematical problem
                |
                v
2. Text / Image Input Processing
                |
                v
3. Image OCR (if image input)
                |
                v
4. Mathematical Expression Extraction
                |
                v
5. Mathematical Normalization
                |
                v
6. Concept Detection
                |
                v
7. Difficulty Detection
                |
                v
8. Semantic Cache Lookup
                |
          -------------
          |           |
       Cache Hit   Cache Miss
          |           |
          |           v
          |      Native Solver
          |           |
          |           v
          |         SymPy
          |           |
          |           v
          |      LLM Fallback
          |       (if needed)
          |           |
          -------------
                |
                v
9. Teacher-Style Step Generation
                |
                v
10. Solution Verification
                |
                v
11. Display Final Answer
                |
                v
12. Problem History
```

---

## 📊 Current Project Status

**Status: Working Prototype / Current Demo Version**

The current prototype demonstrates:

- Text-based mathematical problem solving.
- Image-based mathematical OCR workflow.
- Linear, quadratic, and cubic equation solving.
- Differentiation and integration.
- Symbolic computation using SymPy.
- Semantic cache and similarity lookup.
- AI-based fallback solving.
- Teacher-style step-by-step explanations.
- Mathematical verification information.
- Interactive Streamlit dashboard.

---

## 🚀 Future Improvements

- Complete natural-language mathematical question understanding.
- Improve handwritten and printed mathematical OCR accuracy.
- Add more dedicated mathematical solvers.
- Expand support for advanced mathematical categories.
- Improve dynamic and mathematically precise step generation.
- Expand semantic cache with a larger collection of solved examples.
- Improve input validation and error handling.
- Enhance student-friendly mathematical explanations.
- Deploy the application for wider accessibility.

---

## 🎯 Project Vision

AI Math Solver aims to make mathematics more accessible and understandable by combining symbolic computation, semantic retrieval, and AI-powered reasoning.

The goal is not simply to calculate an answer, but to help students understand the logic and mathematical steps behind every solution.

**Solve • Learn • Understand • Excel**
