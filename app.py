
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

    
    col1, col2 = st.columns([1, 3])

    with col1:
        st.image(
            "paras-profile.jpg",
            width=180
        )

    with col2:
        st.header("Hello, I am Paras Jalandra")
        st.subheader(
            "MBA Student | Business & Marketing Enthusiast"
        )


    st.subheader(
        "MBA Student | Business & Marketing Enthusiast"
    )

    st.write("""
    I am an MBA student with an academic background
    in Hotel Management and a growing interest in
    Marketing, Digital Marketing and Business Strategy.

    During my MBA journey, I have worked on academic
    projects, live business assignments and practical
    research activities.

    These experiences have helped me understand how
    businesses operate, attract customers and make
    informed decisions.

    I am particularly interested in understanding how
    marketing, technology, data and Artificial
    Intelligence can help organisations improve
    their business performance.
    """)

    st.subheader("My Career Interests")

    st.markdown("""
    - Digital Marketing
    - Brand Management
    - Business Strategy
    - Marketing Analytics
    - Business Development
    """)

    st.subheader("My Career Goal")

    st.write("""
    My goal is to develop practical business knowledge,
    improve my professional skills and build a career
    in marketing and business management.
    """)


    st.subheader("Education")
    st.write("**MBA / PGDM** – FIIB, New Delhi")
    st.write("**Graduation** – Hotel Management")

elif page == "Skills":
    st.title("My Skills & Competencies")

    st.write(
        "Skills I have developed through my MBA, "
        "academic projects and practical learning."
    )

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Marketing Skills")
        st.markdown("""
        - Digital Marketing
        - Social Media Marketing
        - Brand Positioning
        - Market Research
        - STP Analysis
        - Content Planning
        """)

        st.subheader("Business Skills")
        st.markdown("""
        - Business Strategy
        - Business Research
        - Customer Understanding
        - Lead Attribution
        - Problem Solving
        """)

    with col2:
        st.subheader("Analytical Skills")
        st.markdown("""
        - Financial Analysis
        - Cost Analysis
        - CVP Analysis
        - Data Interpretation
        - Excel-based Reporting
        """)

        st.subheader("Technical Skills")
        st.markdown("""
        - Microsoft Excel
        - Microsoft PowerPoint
        - Canva
        - LinkedIn
        - Streamlit
        - Generative AI Tools
        """)

    st.info(
        "I continue to improve these skills through "
        "practical projects and continuous learning."
    )


elif page == "Projects":
    st.title("Academic Projects & Practical Work")

    projects = [
        (
            "Ather – Business Strategy Capstone",
            "Studied the electric vehicle industry, customer concerns, "
            "business model, market challenges and strategic opportunities "
            "through team research and practitioner interaction."
        ),
        (
            "Retail Business – Financial Analysis",
            "Worked on retail business cost analysis, contribution margin, "
            "CVP analysis, financial calculations and an Excel-based "
            "business dashboard."
        ),
        (
            "Retail Industry – Economics Field Study",
            "Conducted a field study of a clothing retail business through "
            "owner interaction, business observations and economic analysis."
        ),
        (
            "Diamond Matrimonial Services – Social Media Marketing",
            "Worked on LinkedIn business page development, brand positioning, "
            "target audience identification and Instagram content planning."
        )
    ]

    for title, description in projects:
        with st.container(border=True):
            st.subheader(title)
            st.write(description)


 
elif page == "Certifications":
    st.title("Certifications & Learning")

    st.write(
        "A collection of courses and certifications "
        "completed during my MBA journey."
    )

    st.subheader("My Learning Journey")

    st.info(
        "This section will showcase my completed "
        "certifications and professional learning."
    )

    st.markdown("""
    ### Certification Details

    Add your completed certificates here.

    For each certificate, include:
    - Course Name
    - Issuing Platform
    - Completion Date
    - Certificate Link
    """)

    st.subheader("Continuous Learning")

    st.write(
        "I believe in continuous learning and regularly "
        "work on developing my marketing, business "
        "and technology skills."
    )


   
elif page == "AI & Technology":
    st.title("AI & Technology")

    st.write(
        "Exploring how Artificial Intelligence and "
        "technology are changing the modern workplace."
    )

    st.subheader("AI Tools I Explore")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        ### ChatGPT
        - Research assistance
        - Content development
        - Idea generation
        - Learning support

        ### Canva AI
        - Visual content creation
        - Design assistance
        - Marketing creatives
        """)

    with col2:
        st.markdown("""
        ### Generative AI
        - Understanding AI applications
        - Productivity improvement
        - Business research

        ### Streamlit
        - Building a professional portfolio
        - Understanding web applications
        """)

    st.subheader("AI in Business & Marketing")

    st.write("""
    Artificial Intelligence is changing how businesses
    understand customers, create content, analyse data
    and make decisions.

    I am interested in learning how organisations can
    use AI to improve marketing activities, customer
    experience and workplace productivity.
    """)

    st.subheader("My Learning Focus")

    st.markdown("""
    - Prompt Engineering
    - AI-powered Marketing
    - Business Automation
    - Data-driven Decision Making
    - Future of Work
    """)

    st.info(
        "My focus is on learning and applying AI tools "
        "responsibly in business and marketing."
    )


    
elif page == "Contact":
    st.title("Let's Connect")

    st.write("""
    I am always interested in connecting with
    professionals, learning from new experiences
    and exploring opportunities in marketing
    and business management.
    """)

    st.subheader("Contact Information")

    st.markdown(
        "**Name:** Paras Jalandra"
    )

    st.markdown(
        "**Email:** Parasjalandra1510@gmail.com"
    )

    st.markdown(
        "**LinkedIn:** [Connect with me](www.linkedin.com/in/parasjalandra)"
    )

    st.divider()

    st.subheader("Professional Interests")

    st.write("""
    - Marketing Opportunities
    - Digital Marketing
    - Brand Management
    - Business Strategy
    - Professional Networking
    """)

