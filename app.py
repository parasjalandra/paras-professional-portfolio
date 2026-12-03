
import streamlit as st

st.set_page_config(
    page_title="Paras Jalandra | Professional Portfolio",
    page_icon="🎓",
    layout="wide"
)

st.markdown("""
<style>
.main {
    background-color: #f7f8fa;
}
.hero {
    background-color: #142d4e;
    padding: 35px;
    border-radius: 15px;
    color: white;
}
.hero h1 {
    color: white;
    font-size: 42px;
}
.hero p {
    color: #e5edf5;
    font-size: 17px;
}
.project {
    background: white;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #e3e8ef;
    margin-bottom: 12px;
}
</style>
""", unsafe_allow_html=True)

st.sidebar.title("PARAS JALANDRA")
page = st.sidebar.radio(
    "Explore My Portfolio",
    ["Home", "About Me", "Skills", "Projects",
     "Certifications", "AI & Technology", "Contact"]
)

if page == "Home":
    st.markdown("""
    <div class="hero">
        <h1>Paras Jalandra</h1>
        <p>MBA Student | Business & Marketing Enthusiast</p>
        <p>
        Building business knowledge, developing digital skills
        and preparing for an AI-driven workplace.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.write("")
    st.subheader("Welcome to My Professional Portfolio")
    st.write("""
    This portfolio presents my academic journey, practical projects,
    professional skills and learning experiences during my MBA.
    """)

    c1, c2, c3 = st.columns(3)
    c1.metric("Academic Projects", "4+")
    c2.metric("Core Interest", "Marketing")
    c3.metric("Learning Focus", "AI & Business")

    st.subheader("What I Am Interested In")
    st.write("""
    - Digital and Brand Marketing
    - Business Strategy
    - Data Analysis
    - AI and Future of Work
    """)

elif page == "About Me":
    st.title("About Me")
    st.write("""
    Hello! I am Paras Jalandra, an MBA student at the
    Fortune Institute of International Business (FIIB), New Delhi.

    I completed my graduation in Hotel Management and later
    pursued an MBA to develop my understanding of business,
    marketing and management.

    I am interested in digital marketing, brand strategy,
    business analysis and the changing role of AI in business.

    My objective is to combine business understanding,
    analytical thinking and practical skills to contribute
    to an organisation.
    """)

    st.subheader("Education")
    st.write("**MBA / PGDM** – FIIB, New Delhi")
    st.write("**Graduation** – Hotel Management")

elif page == "Skills":
    st.title("Skills & Capabilities")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Business Skills")
        st.write("""
        - Business Research
        - Digital Marketing
        - Brand Positioning
        - Business Strategy
        - Market Analysis
        - Presentation Skills
        """)

    with col2:
        st.subheader("Tools & Analytical Skills")
        st.write("""
        - Microsoft Excel
        - Data Analysis
        - PowerPoint
        - AI Tools – Learning & Application
        - GitHub – Learning
        - Streamlit – Learning
        """)


elif page == "Projects":
    st.title("Academic Projects & Practical Work")

    projects = [
        (
            "Ather – Business Strategy Capstone",
            "Studied the electric vehicle industry, business challenges, "
            "customer concerns and Ather's business model through "
            "practitioner interaction and team research."
        ),
        (
            "Diamond Matrimonial Services – Digital Marketing",
            "Worked on LinkedIn business page development, brand "
            "positioning, target audience and Instagram content planning."
        ),
        (
            "Retail Business – Financial Analysis",
            "Worked on retail cost analysis, contribution margin, "
            "CVP analysis and an Excel-based business dashboard."
        ),
        (
            "Retail Industry – Economics Field Study",
            "Studied a clothing retail business through owner interaction, "
            "business observations and economic analysis."
        )
    ]

    for title, description in projects:
        with st.container(border=True):
            st.subheader(title)
            st.write(description)
            st.caption(
                "Project evidence and individual contribution "
                "will be added here."
            )


elif page == "Certifications":
    st.title("Certifications & Learning")

    st.write("""
    This section will showcase my completed professional
    learning courses and verified certificates.
    """)

    courses = [
        "Agentic Workflows",
        "GitHub",
        "Streamlit",
        "Persistent-Data Tools"
    ]

    for course in courses:
        with st.container(border=True):
            st.write(f"**{course}**")
            st.caption(
                "Add your certificate and verification link "
                "after completing the course."
            )

elif page == "AI & Technology":
    st.title("AI & Technology Learning")

    st.write("""
    I am developing my understanding of how AI and digital
    technologies are changing business operations and
    professional work.

    **My learning areas:**
    - AI-enabled business workflows
    - Agentic AI concepts
    - GitHub and version control
    - Streamlit applications
    - Data and digital tools
    """)

elif page == "Contact":
    st.title("Let's Connect")

    st.write("Thank you for visiting my professional portfolio.")

    st.write("**Name:** Paras Jalandra")
    st.write("**Institution:** FIIB, New Delhi")
    st.write("**LinkedIn:** Add your LinkedIn profile URL")
    st.write("**Email:** Add your professional email address")

st.sidebar.markdown("---")
st.sidebar.caption("© 2026 Paras Jalandra | Professional Portfolio")
