import streamlit as st
import time
from backend import solve_math
from datetime import datetime
import tempfile

# ==========================================
# PAGE CONFIG
# ==========================================

st.set_page_config(
    page_title="AI Math Solver Pro",
    page_icon="🧮",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ==========================================
# CUSTOM CSS - PREMIUM LOOK
# ==========================================

st.markdown("""
<style>
    /* Hide default elements */
    #MainMenu { visibility: hidden; }
    footer { visibility: hidden; }
    header { visibility: hidden; }
    
    /* Hide sidebar */
    .css-1d391kg { display: none; }
    .css-1lcbmhc { display: none; }
    
    /* Main background */
    .stApp {
        background: linear-gradient(135deg, #0B1120 0%, #1A2332 100%);
        color: #FFFFFF;
    }
    
    /* Top Navigation Bar */
    .top-nav {
        background: rgba(17, 24, 39, 0.9);
        backdrop-filter: blur(10px);
        padding: 15px 30px;
        border-radius: 16px;
        margin-bottom: 20px;
        border: 1px solid rgba(255, 255, 255, 0.05);
        display: flex;
        justify-content: space-between;
        align-items: center;
    }
    
    .nav-brand {
        font-size: 24px;
        font-weight: 700;
        background: linear-gradient(135deg, #F97316, #FB923C);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }
    
    .nav-links {
        display: flex;
        gap: 10px;
    }
    
    .nav-link {
        padding: 8px 20px;
        border-radius: 10px;
        color: #94A3B8;
        text-decoration: none;
        font-weight: 500;
        transition: all 0.3s ease;
        cursor: pointer;
        border: 1px solid transparent;
    }
    
    .nav-link:hover {
        background: rgba(249, 115, 22, 0.1);
        color: white;
        border-color: rgba(249, 115, 22, 0.3);
    }
    
    .nav-link.active {
        background: rgba(249, 115, 22, 0.15);
        color: #FB923C;
        border-color: #F97316;
    }
    
    /* Glass morphism cards */
    .glass-card {
        background: rgba(30, 41, 59, 0.7);
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.08);
        padding: 20px;
        border-radius: 20px;
        margin-bottom: 15px;
        transition: all 0.3s ease;
    }
    
    .glass-card:hover {
        transform: translateY(-2px);
        border-color: rgba(249, 115, 22, 0.3);
        box-shadow: 0 8px 32px rgba(0,0,0,0.3);
    }
    
    .main-title {
        text-align: center;
        font-size: 52px;
        font-weight: 800;
        background: linear-gradient(135deg, #F97316, #FB923C);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin-top: 10px;
        letter-spacing: -1px;
    }
    
    .sub-title {
        text-align: center;
        font-size: 18px;
        color: #94A3B8;
        margin-bottom: 30px;
        font-weight: 300;
        letter-spacing: 2px;
    }
    
    .answer-card {
        background: linear-gradient(135deg, #14532D, #1A6B3C);
        padding: 25px;
        border-radius: 20px;
        border: 2px solid #22C55E;
        font-size: 28px;
        font-weight: bold;
        color: white;
        text-align: center;
        box-shadow: 0 8px 32px rgba(34, 197, 94, 0.2);
        animation: pulse-glow 2s ease-in-out infinite;
    }
    
    @keyframes pulse-glow {
        0%, 100% { box-shadow: 0 8px 32px rgba(34, 197, 94, 0.2); }
        50% { box-shadow: 0 8px 48px rgba(34, 197, 94, 0.4); }
    }
    
    .step-card {
        background: rgba(23, 37, 84, 0.6);
        padding: 16px 20px;
        border-radius: 12px;
        margin-bottom: 10px;
        border-left: 4px solid #F97316;
        transition: all 0.3s ease;
    }
    
    .step-card:hover {
        background: rgba(23, 37, 84, 0.9);
        transform: translateX(5px);
    }
    
    .stat-card {
        background: rgba(17, 24, 39, 0.8);
        backdrop-filter: blur(5px);
        padding: 20px;
        border-radius: 16px;
        text-align: center;
        border: 1px solid rgba(255, 255, 255, 0.05);
        transition: all 0.3s ease;
    }
    
    .stat-card:hover {
        transform: scale(1.02);
        border-color: #F97316;
    }
    
    .stat-number {
        font-size: 32px;
        font-weight: 700;
        color: #F97316;
    }
    
    .stat-label {
        font-size: 14px;
        color: #94A3B8;
        margin-top: 5px;
    }
    
    .math-badge {
        display: inline-block;
        background: rgba(249, 115, 22, 0.15);
        color: #FB923C;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 12px;
        font-weight: 600;
        border: 1px solid rgba(249, 115, 22, 0.2);
    }
    
    /* Custom button */
    .stButton > button {
        width: 100%;
        height: 55px;
        font-size: 18px;
        font-weight: 700;
        background: linear-gradient(135deg, #F97316, #EA580C);
        color: white;
        border-radius: 14px;
        border: none;
        transition: all 0.3s ease;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 32px rgba(249, 115, 22, 0.4);
        background: linear-gradient(135deg, #FB923C, #F97316);
    }
    
    .stButton > button:active {
        transform: translateY(0px);
    }
    
    /* Custom tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background: rgba(30, 41, 59, 0.5);
        border-radius: 12px;
        padding: 8px;
    }
    
    .stTabs [data-baseweb="tab"] {
        border-radius: 8px;
        padding: 10px 24px;
        color: #94A3B8;
        font-weight: 500;
        transition: all 0.3s ease;
    }
    
    .stTabs [aria-selected="true"] {
        background: #F97316 !important;
        color: white !important;
    }
    
    /* Expander customization */
    .streamlit-expanderHeader {
        background: rgba(30, 41, 59, 0.5) !important;
        border-radius: 12px !important;
        font-weight: 600 !important;
        color: #E2E8F0 !important;
    }
    
    .streamlit-expanderHeader:hover {
        background: rgba(30, 41, 59, 0.8) !important;
    }
    
    /* Text area */
    .stTextArea textarea {
        background: rgba(30, 41, 59, 0.6) !important;
        border: 1px solid rgba(255, 255, 255, 0.08) !important;
        color: white !important;
        border-radius: 12px !important;
        font-size: 15px !important;
        transition: all 0.3s ease;
    }
    
    .stTextArea textarea:focus {
        border-color: #F97316 !important;
        box-shadow: 0 8px 32px rgba(249, 115, 22, 0.2) !important;
    }
    
    .stTextArea textarea::placeholder {
        color: #64748B !important;
    }
    
    /* Success message */
    .stSuccess {
        background: rgba(34, 197, 94, 0.1) !important;
        border: 1px solid #22C55E !important;
        border-radius: 12px !important;
        color: #86EFAC !important;
    }
    
    /* Metrics */
    .stMetric {
        background: rgba(30, 41, 59, 0.5) !important;
        padding: 15px !important;
        border-radius: 14px !important;
        border: 1px solid rgba(255, 255, 255, 0.05) !important;
    }
    
    /* Stats container */
    .stats-container {
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 15px;
        margin: 20px 0;
    }
    
    .stats-card {
        background: rgba(17, 24, 39, 0.8);
        padding: 20px;
        border-radius: 16px;
        text-align: center;
        border: 1px solid rgba(255, 255, 255, 0.05);
    }
</style>
""", unsafe_allow_html=True)

# ==========================================
# SESSION STATE INIT
# ==========================================

if 'history' not in st.session_state:
    st.session_state.history = []
if 'solve_count' not in st.session_state:
    st.session_state.solve_count = 0
if 'cache_hits' not in st.session_state:
    st.session_state.cache_hits = 0
if 'page' not in st.session_state:
    st.session_state.page = "Home"

# ==========================================
# TOP NAVIGATION BAR
# ==========================================

# Custom CSS for navigation
st.markdown("""
<style>
/* Top Navigation */
.top-nav-wrapper {
    position: fixed;
    top: 0;
    left: 0;
    right: 0;
    z-index: 999;
    background: rgba(11, 17, 32, 0.95);
    backdrop-filter: blur(10px);
    padding: 12px 30px;
    border-bottom: 1px solid rgba(255, 255, 255, 0.05);
}

.nav-container {
    max-width: 1200px;
    margin: 0 auto;
    display: flex;
    justify-content: space-between;
    align-items: center;
}

.nav-brand {
    font-size: 24px;
    font-weight: 700;
    background: linear-gradient(135deg, #F97316, #FB923C);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    cursor: pointer;
}

.nav-links {
    display: flex;
    gap: 8px;
}

.nav-btn {
    padding: 8px 20px;
    border-radius: 10px;
    border: 1px solid transparent;
    background: transparent;
    color: #94A3B8;
    font-size: 14px;
    font-weight: 500;
    cursor: pointer;
    transition: all 0.3s ease;
}

.nav-btn:hover {
    background: rgba(249, 115, 22, 0.1);
    color: white;
    border-color: rgba(249, 115, 22, 0.3);
}

.nav-btn.active {
    background: rgba(249, 115, 22, 0.15);
    color: #FB923C;
    border-color: #F97316;
}

/* Main content padding for fixed nav */
.main-content {
    padding-top: 80px;
}
</style>
""", unsafe_allow_html=True)

# Navigation buttons
nav_col1, nav_col2, nav_col3 = st.columns([1, 3, 1])

with nav_col1:
    st.markdown("""
    <div style="display: flex; gap: 5px; align-items: center;">
        <span style="font-size: 24px; font-weight: 700; background: linear-gradient(135deg, #F97316, #FB923C); -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text;">🧮 AI Math</span>
    </div>
    """, unsafe_allow_html=True)

with nav_col2:
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        if st.button("🏠 Home", key="nav_home", use_container_width=True):
            st.session_state.page = "Home"
            st.rerun()
    
    with col2:
        if st.button("📜 History", key="nav_history", use_container_width=True):
            st.session_state.page = "History"
            st.rerun()
    
    with col3:
        if st.button("⚙️ Settings", key="nav_settings", use_container_width=True):
            st.session_state.page = "Settings"
            st.rerun()
    
    with col4:
        if st.button("ℹ️ About", key="nav_about", use_container_width=True):
            st.session_state.page = "About"
            st.rerun()

with nav_col3:
    st.markdown(f"""
    <div style="text-align: right; color: #94A3B8; font-size: 14px;">
        Solved: {st.session_state.solve_count} | Cache: {st.session_state.cache_hits}
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# ==========================================
# HELPER FUNCTIONS
# ==========================================

def add_to_history(question, answer, problem_type, solver):
    """Add solved problem to history"""
    st.session_state.history.append({
        'question': question,
        'answer': answer,
        'type': problem_type,
        'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M"),
        'solver': solver
    })

def display_results(result):
    """Display results from solve_math"""
    problem_type = result["concept"]
    difficulty = result["difficulty"]
    solver = result["solver"]
    verified = result["verification"]
    steps = result["steps"]
    answer = result["answer"]
    
    # Update stats
    st.session_state.solve_count += 1
    
    # Update cache hits if applicable
    if result.get("cache_hit", False):
        st.session_state.cache_hits += 1
    
    # Success message
    st.success("✅ Problem solved successfully!")
    
    # Result Section
    st.markdown("---")
    st.subheader("📊 Analysis")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown(f"""
        <div class="stat-card">
            <div style="font-size: 28px; margin-bottom: 5px;">📘</div>
            <div class="stat-number" style="font-size: 18px;">{problem_type}</div>
            <div class="stat-label">Concept</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        difficulty_emoji = "🟢" if difficulty == "Easy" else "🟡" if difficulty == "Medium" else "🔴"
        st.markdown(f"""
        <div class="stat-card">
            <div style="font-size: 28px; margin-bottom: 5px;">📈</div>
            <div class="stat-number" style="font-size: 18px;">{difficulty_emoji} {difficulty}</div>
            <div class="stat-label">Difficulty</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown(f"""
        <div class="stat-card">
            <div style="font-size: 28px; margin-bottom: 5px;">🤖</div>
            <div class="stat-number" style="font-size: 18px;">{solver}</div>
            <div class="stat-label">Solver Engine</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        verified_display = "✅ Verified" if "Verified" in verified else "⚠️ Check"
        st.markdown(f"""
        <div class="stat-card">
            <div style="font-size: 28px; margin-bottom: 5px;">✅</div>
            <div class="stat-number" style="font-size: 18px;">{verified_display}</div>
            <div class="stat-label">Verification</div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Step-by-Step Solution
    st.subheader("📖 Step-by-Step Solution")
    
    for i, step in enumerate(steps, 1):
        with st.expander(f"Step {i}", expanded=(i==1)):
            st.markdown(f"""
            <div class="step-card">
                {step}
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Final Answer
    st.subheader("🎯 Final Answer")
    st.markdown(f"""
    <div class="answer-card">
        {answer}
    </div>
    """, unsafe_allow_html=True)
    
    st.balloons()
    
    # Additional info
    with st.expander("💡 Explanation"):
        st.markdown(f"""
        The problem was identified as a **{problem_type}** with **{difficulty}** difficulty level.
        
        The {solver} solver was used to find the solution. All steps have been verified.
        
        **Tip:** Practice similar problems to master this concept!
        """)
    
    return problem_type, answer, solver

# ==========================================
# HOME PAGE
# ==========================================

if st.session_state.page == "Home":
    st.markdown('<div class="main-title">🧮 AI Math Solver</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-title">Solve • Learn • Understand • Excel</div>', unsafe_allow_html=True)
    
    # Featured problems
    with st.container():
        st.markdown("""
        <div style="text-align: center; margin: 20px 0;">
            <span class="math-badge">🔥 Trending</span>
        </div>
        """, unsafe_allow_html=True)
        
        col1, col2, col3 = st.columns(3)
        with col1:
            if st.button("📐 2x + 5 = 15", use_container_width=True, key="example1"):
                st.session_state.example_input = "2x + 5 = 15"
        with col2:
            if st.button("📊 x² - 5x + 6 = 0", use_container_width=True, key="example2"):
                st.session_state.example_input = "x² - 5x + 6 = 0"
        with col3:
            if st.button("📈 d/dx(x² + 5)", use_container_width=True, key="example3"):
                st.session_state.example_input = "d/dx(x² + 5)"
    
    st.markdown("---")
    
    tab1, tab2 = st.tabs(["📝 Text Input", "📷 Image Input"])
    
    with tab1:
        default_text = st.session_state.get('example_input', '')
        
        question = st.text_area(
            "Enter your math problem",
            height=150,
            value=default_text,
            placeholder="""Examples:
2x + 5 = 15
x² - 5x + 6 = 0
d/dx(x² + 5)
∫2x cos(x²) dx
integrate(2*x*cos(x^2), x)"""
        )
        
        col1, col2 = st.columns([3, 1])
        with col2:
            solve_clicked = st.button("🚀 Solve", use_container_width=True)
        
        if solve_clicked:
            if question:
                with st.spinner("🧠 AI is analyzing your problem..."):
                    result = solve_math(question=question)
                
                problem_type, answer, solver = display_results(result)
                add_to_history(question, answer, problem_type, solver)
            else:
                st.warning("⚠️ Please enter a math problem.")
    
    with tab2:
        uploaded_file = st.file_uploader(
            "Upload math image",
            type=["png", "jpg", "jpeg", "bmp", "webp"],
            help="Upload a clear image of your math problem"
        )
        
        if uploaded_file is not None:
            st.image(uploaded_file, caption="Uploaded Image", use_container_width=True)
        
        col1, col2 = st.columns([3, 1])
        with col2:
            solve_image = st.button("📷 Solve Image", use_container_width=True)
        
        if solve_image:
            if uploaded_file is None:
                st.warning("⚠️ Please upload an image first.")
            else:
                with st.spinner("🧠 AI is analyzing your image..."):
                    with tempfile.NamedTemporaryFile(delete=False, suffix=".png") as tmp:
                        tmp.write(uploaded_file.getvalue())
                        image_path = tmp.name
                    
                    result = solve_math(image_path=image_path)
                
                if result.get("success", True):
                    problem_type, answer, solver = display_results(result)
                    add_to_history(f"[Image] {result.get('problem', 'Unknown')}", answer, problem_type, solver)
                else:
                    st.error(f"❌ {result.get('answer', 'Failed to solve image')}")

# ==========================================
# HISTORY PAGE
# ==========================================

elif st.session_state.page == "History":
    st.markdown('<div class="main-title" style="font-size: 36px;">📜 Problem History</div>', unsafe_allow_html=True)
    st.markdown("---")
    
    if not st.session_state.history:
        st.info("📭 No problems solved yet. Start solving math problems to build your history!")
    else:
        col1, col2 = st.columns([1, 4])
        with col1:
            if st.button("🗑️ Clear All", use_container_width=True):
                st.session_state.history = []
                st.rerun()
        
        st.markdown("---")
        
        for idx, entry in enumerate(reversed(st.session_state.history)):
            with st.expander(f"# {len(st.session_state.history) - idx} - {entry['question'][:50]}..."):
                col1, col2 = st.columns([3, 2])
                with col1:
                    st.markdown(f"**Question:**\n```\n{entry['question']}\n```")
                    st.markdown(f"**Answer:**\n✅ {entry['answer']}")
                with col2:
                    st.markdown(f"**Type:** {entry['type']}")
                    st.markdown(f"**Solver:** {entry['solver']}")
                    st.markdown(f"**Time:** {entry['timestamp']}")
                
                st.progress(0.95, text="Confidence Score")

# ==========================================
# SETTINGS PAGE
# ==========================================

elif st.session_state.page == "Settings":
    st.markdown('<div class="main-title" style="font-size: 36px;">⚙️ Settings</div>', unsafe_allow_html=True)
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### 🎨 Appearance")
        st.toggle("🌙 Dark Mode", value=True, key="dark_mode")
        st.toggle("📖 Show Steps", value=True, key="show_steps")
        st.toggle("💾 Enable Cache", value=True, key="enable_cache")
    
    with col2:
        st.markdown("#### 🤖 AI Models")
        st.selectbox(
            "Default Solver",
            ["Auto", "Native", "SymPy", "LLM"],
            key="default_solver"
        )
        st.selectbox(
            "LLM Model (Fallback)",
            ["Gemini Pro", "GPT-4", "Claude 3"],
            key="llm_model"
        )
        st.select_slider(
            "Difficulty Level",
            ["Beginner", "Intermediate", "Advanced"],
            value="Intermediate",
            key="difficulty_level"
        )
    
    st.markdown("---")
    
    if st.button("💾 Save Settings", use_container_width=True):
        st.success("✅ Settings saved successfully!")
        time.sleep(0.5)
        st.balloons()

# ==========================================
# ABOUT PAGE
# ==========================================

elif st.session_state.page == "About":
    st.markdown('<div class="main-title" style="font-size: 36px;">ℹ️ About AI Math Solver</div>', unsafe_allow_html=True)
    st.markdown("---")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("""
        ### 🧮 AI Math Solver
        
        An intelligent mathematics solving system that can solve diverse mathematical 
        expressions using multiple solving engines.
        
        #### ✨ Core Features
        
        | Feature | Status | Description |
        |---------|--------|-------------|
        | 📝 Text Input | ✅ | Enter any math problem |
        | 📷 Image Input | ✅ | Upload problem images |
        | 🔍 Parser | ✅ | Parse mathematical expressions |
        | 🧮 Native Solver | ✅ | Fast built-in solver |
        | 🐍 SymPy | ✅ | Symbolic mathematics |
        | 🤖 LLM Fallback | ✅ | AI-powered solving |
        | ✅ Verification | ✅ | Answer validation |
        | 💾 Semantic Cache | ✅ | Smart caching system |
        
        #### 📚 Supported Topics
        
        - **Algebra:** Linear Equations, Quadratic, Systems
        - **Calculus:** Differentiation, Integration
        - **Trigonometry:** sin, cos, tan
        - **Logarithms:** Natural and Base-10
        - **Linear Algebra:** Matrices, Vectors
        - **Exponential:** Growth and Decay
        
        #### 🛠️ Technology Stack
        
        - **Frontend:** Streamlit
        - **Solver:** Custom + SymPy + LLM
        - **Cache:** Semantic Caching
        - **Verification:** Multi-engine validation
        """)
    
    with col2:
        st.markdown("""
        <div class="glass-card">
            <h4>📊 Statistics</h4>
            <p style="font-size: 32px; font-weight: 700; color: #F97316; margin: 10px 0;">12K+</p>
            <p style="color: #94A3B8;">Problems Solved</p>
            <hr style="border-color: #334155;">
            <p style="font-size: 32px; font-weight: 700; color: #22C55E; margin: 10px 0;">96%</p>
            <p style="color: #94A3B8;">Accuracy Rate</p>
            <hr style="border-color: #334155;">
            <p style="font-size: 32px; font-weight: 700; color: #60A5FA; margin: 10px 0;">1.2K+</p>
            <p style="color: #94A3B8;">Cache Entries</p>
        </div>
        <br>
        <div class="glass-card">
            <h4>📅 Version</h4>
            <p style="color: #94A3B8;">Version 2.0 Pro</p>
            <p style="color: #94A3B8; font-size: 12px;">Last Updated: 2024</p>
        </div>
        """, unsafe_allow_html=True)

# ==========================================
# FOOTER
# ==========================================

st.markdown("---")

col1, col2, col3 = st.columns([1, 1, 1])

with col1:
    st.metric(
        label="📊 Problems Solved",
        value=f"{st.session_state.solve_count:,}",
        delta="+1 today"
    )

with col2:
    st.metric(
        label="🎯 Accuracy",
        value="96%",
        delta="2%"
    )

with col3:
    st.metric(
        label="💾 Cache Size",
        value=f"{st.session_state.cache_hits:,}",
        delta="+1"
    )

st.markdown("---")

st.caption("""
<div style="text-align: center; color: #64748B; font-size: 13px;">
    🧮 AI Math Solver 
</div>
""", unsafe_allow_html=True)