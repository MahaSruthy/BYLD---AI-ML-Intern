import streamlit as st
import ollama
from pypdf import PdfReader

st.set_page_config(page_title="AI Interview Assistant", layout="centered")

st.title("💬 AI Resume Analyzer & Interview Assistant")

# ---------------- SESSION ----------------
if "messages" not in st.session_state:
    st.session_state.messages = []

if "resume_text" not in st.session_state:
    st.session_state.resume_text = ""

# ---------------- WARMUP ----------------
@st.cache_resource
def warmup():
    try:
        ollama.chat(
            model="phi",
            messages=[{"role": "user", "content": "hi"}],
            options={"num_predict": 10}
        )
    except:
        pass

warmup()

# ---------------- UPLOAD ----------------
uploaded_file = st.file_uploader("📄 Upload your resume (PDF)", type="pdf")

if uploaded_file:
    reader = PdfReader(uploaded_file)
    text = ""

    for page in reader.pages:
        content = page.extract_text()
        if content:
            text += content

    if text.strip():
        st.session_state.resume_text = text[:400]
        st.success("✅ Resume loaded successfully")
    else:
        st.error("❌ Could not read PDF")

# ---------------- BUTTONS ----------------
if st.session_state.resume_text:

    col1, col2 = st.columns(2)

    # -------- ANALYZE --------
    with col1:
        if st.button("🔍 Analyze Resume"):
            with st.spinner("Analyzing..."):
                prompt = f"""
Resume:
{st.session_state.resume_text}

Act as a senior HR.

Give output in this format:

🔹 Key Highlights:
• Important achievements and experiences

🔹 Core Skills:
• Clearly highlight technical + soft skills

🔹 Strengths:
• What candidate is strong at

🔹 Weak Areas:
• Missing skills or improvements

🔹 Best Job Role:
• Most suitable role

Keep it crisp and professional.
"""

                response = ollama.chat(
                    model="phi",
                    messages=[
                        {
                            "role": "system",
                            "content": """
You are an expert HR recruiter.

Rules:
- Extract only important points
- Highlight skills clearly
- Use bullet points
- Max 5 points per section
- No long paragraphs
"""
                        },
                        {"role": "user", "content": prompt}
                    ],
                    options={"num_predict": 300}
                )

                result = response["message"]["content"]

                st.subheader("🧠 Resume Analysis")
                st.write(result)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": "📄 Resume Analysis:\n" + result
                })

    # -------- QUESTIONS --------
    with col2:
        if st.button("💼 Generate Questions"):
            with st.spinner("Generating..."):
                prompt = f"""
Resume:
{st.session_state.resume_text}

Act as an interviewer from top MNC companies.

Generate 5 HIGH-QUALITY interview questions:
- Based on candidate skills
- Mix Technical + HR
- Similar to real MNC interviews

Rules:
- Must be relevant to resume
- No generic questions
- No answers
"""

                response = ollama.chat(
                    model="phi",
                    messages=[
                        {
                            "role": "system",
                            "content": """
You are a senior interviewer.

Rules:
- Ask only resume-based questions
- Make them realistic and professional
- Mix technical and HR
- Output only 5 questions
"""
                        },
                        {"role": "user", "content": prompt}
                    ],
                    options={"num_predict": 320}
                )

                result = response["message"]["content"]

                st.subheader("💼 MNC Interview Questions")
                st.write(result)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": "💼 Interview Questions:\n" + result
                })

# ---------------- CHAT HISTORY ----------------
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ---------------- CHAT INPUT ----------------
user_input = st.chat_input("Ask about your resume or interview...")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})

    with st.chat_message("user"):
        st.markdown(user_input)

    prompt = f"""
Resume:
{st.session_state.resume_text}

User Question:
{user_input}

Give crisp, high-value answer.
"""

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = ollama.chat(
                model="tinyllama",
                messages=[
                    {
                        "role": "system",
                        "content": """
You are an expert interview coach.

Rules:
- Give only most important insights
- Max 5 bullet points
- Each point 1–2 lines
- No long paragraphs
- Be practical and professional
- Always complete answer
"""
                    },
                    {"role": "user", "content": prompt}
                ],
                options={"num_predict": 250}
            )

            reply = response["message"]["content"]

            st.markdown(reply)

            st.session_state.messages.append({
                "role": "assistant",
                "content": reply
            })