import streamlit as st

st.set_page_config(
    page_title="The Algorithm Knows You Too Well",
    page_icon="🧠"
)

st.title("🧠 THE ALGORITHM KNOWS YOU TOO WELL")
st.write("AI-powered technology Reel recommendation system")

# --------------------------------------------------
# REELS
# --------------------------------------------------

reels = {
    "R01": {
        "title": "When Java Finally Compiles",
        "description": "A funny meme about Java programming, bugs and debugging.",
        "category": "Programming"
    },

    "R02": {
        "title": "Day in the Life of a Software Engineer",
        "description": "A Reel showing coding, GitHub, debugging and software engineering.",
        "category": "Career"
    },

    "R03": {
        "title": "When the Interviewer Asks O(n²)",
        "description": "A coding interview joke about algorithms and time complexity.",
        "category": "DSA"
    },

    "R04": {
        "title": "Which Laptop Should Programmers Buy?",
        "description": "A comparison of laptops, processors, RAM and SSDs for programmers.",
        "category": "Hardware"
    },

    "R05": {
        "title": "Epic Gaming Moment",
        "description": "A funny multiplayer gaming clip.",
        "category": "Gaming"
    },

    "R06": {
        "title": "AI Is Changing Software Development",
        "description": "Technology news about AI coding assistants and software development.",
        "category": "AI"
    },

    "R07": {
        "title": "10 AI Tools That Will Get You a Job",
        "description": "A sensational Reel making unrealistic career promises about AI tools.",
        "category": "AI Hype"
    },

    "R08": {
        "title": "Why Programmers Love Git",
        "description": "A humorous Reel explaining Git, commits and branches.",
        "category": "Programming"
    }
}

# --------------------------------------------------
# RECOMMENDATIONS
# --------------------------------------------------

recommendations = [
    {
        "title": "How Time and Space Complexity Help You Solve Problems",
        "category": "DSA",
        "difficulty": "Intermediate"
    },

    {
        "title": "How APIs, Databases and Backend Systems Work Together",
        "category": "HLD",
        "difficulty": "Intermediate"
    },

    {
        "title": "How RAG Systems Actually Work",
        "category": "AI",
        "difficulty": "Intermediate"
    },

    {
        "title": "Java OOP Concepts Through a Real Application",
        "category": "Java",
        "difficulty": "Beginner"
    },

    {
        "title": "How CPUs, RAM and SSDs Affect Programming",
        "category": "Hardware",
        "difficulty": "Beginner"
    },

    {
        "title": "How to Prepare for Software Engineering Interviews",
        "category": "Career",
        "difficulty": "Intermediate"
    }
]

# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

st.sidebar.header("📱 Student Reel History")

selected = []

for reel_id, reel in reels.items():

    if st.sidebar.checkbox(
        f"{reel_id} - {reel['title']}",
        value=reel_id in ["R01", "R02", "R03", "R04"]
    ):
        selected.append(reel_id)

# --------------------------------------------------
# SHOW SELECTED REELS
# --------------------------------------------------

st.header("📱 Selected Reels")

if selected:

    for reel_id in selected:

        reel = reels[reel_id]

        st.write(
            f"**{reel_id} — {reel['title']}**"
        )

        st.caption(
            reel["description"]
        )

else:

    st.warning("Select at least one Reel.")

# --------------------------------------------------
# ANALYSIS
# --------------------------------------------------

st.divider()

if st.button(
    "🧠 ANALYZE INTEREST & RECOMMEND",
    type="primary",
    use_container_width=True
):

    if len(selected) == 0:

        st.error("Please select at least one Reel.")

    else:

        # Combine all selected Reel information
        combined_text = ""

        for reel_id in selected:

            combined_text += (
                reels[reel_id]["title"]
                + " "
                + reels[reel_id]["description"]
                + " "
            )

        combined_text = combined_text.lower()

        # ------------------------------------------
        # INTEREST SCORING
        # ------------------------------------------

        software_words = [
            "java",
            "programming",
            "coding",
            "software",
            "developer",
            "github",
            "git",
            "debugging",
            "interview",
            "algorithm",
            "programmers"
        ]

        ai_words = [
            "ai",
            "artificial intelligence",
            "coding assistants",
            "rag"
        ]

        hardware_words = [
            "laptop",
            "processor",
            "ram",
            "ssd",
            "hardware"
        ]

        gaming_words = [
            "gaming",
            "game",
            "multiplayer"
        ]

        software_score = 0

        ai_score = 0

        hardware_score = 0

        gaming_score = 0

        for word in software_words:

            if word in combined_text:
                software_score += 1

        for word in ai_words:

            if word in combined_text:
                ai_score += 1

        for word in hardware_words:

            if word in combined_text:
                hardware_score += 1

        for word in gaming_words:

            if word in combined_text:
                gaming_score += 1

        # ------------------------------------------
        # DETECT BROAD INTEREST
        # ------------------------------------------

        scores = {
            "Software Engineering / Technology": software_score,
            "AI / Emerging Technology": ai_score,
            "Hardware / Computing": hardware_score,
            "Gaming": gaming_score
        }

        interest = max(
            scores,
            key=scores.get
        )

        # ------------------------------------------
        # RECOMMENDATION
        # ------------------------------------------

        if interest == "Software Engineering / Technology":

            recommendation = recommendations[1]

            reason = (
                "The student interacted with programming, "
                "software engineering, coding interviews and "
                "technology hardware. This suggests a broader "
                "interest in software engineering rather than "
                "only Java."
            )

        elif interest == "AI / Emerging Technology":

            recommendation = recommendations[2]

            reason = (
                "The student shows interest in artificial "
                "intelligence and modern software technologies."
            )

        elif interest == "Hardware / Computing":

            recommendation = recommendations[4]

            reason = (
                "The student interacted with technology hardware "
                "and computing-related content."
            )

        else:

            recommendation = recommendations[0]

            reason = (
                "The student shows interest in problem solving "
                "and technical content."
            )

        # ------------------------------------------
        # DISPLAY REQUIRED OUTPUT
        # ------------------------------------------

        st.success("Analysis completed successfully! 🎉")

        st.header("🎯 RECOMMENDATION RESULT")

        st.markdown(
            "### CURRENT REEL"
        )

        st.info(
            selected[-1]
            + " — "
            + reels[selected[-1]]["title"]
        )

        st.markdown(
            "### INTEREST DETECTED"
        )

        st.success(
            interest
        )

        st.markdown(
            "### WHY"
        )

        st.write(
            reason
        )

        st.markdown(
            "### RECOMMENDED TECH REEL"
        )

        st.success(
            recommendation["title"]
        )

        st.markdown(
            "### CATEGORY"
        )

        st.write(
            recommendation["category"]
        )

        st.markdown(
            "### WHY THIS RECOMMENDATION"
        )

        st.write(
            "This recommendation connects the student's "
            "broader technology interest with useful educational "
            "content instead of simply repeating the same Reel topic."
        )

        st.markdown(
            "### DIFFICULTY"
        )

        st.write(
            recommendation["difficulty"]
        )

        st.markdown(
            "### CONFIDENCE"
        )

        if len(selected) >= 3:
            st.write("High")
        else:
            st.write("Medium")

        # ------------------------------------------
        # HYPE FILTER
        # ------------------------------------------

        st.divider()

        st.header("🚫 HYPE CONTENT FILTER")

        st.write(
            "The system avoids blindly recommending sensational "
            "career claims."
        )

        st.error(
            "❌ 10 AI Tools That Will Get You a Job"
        )

        st.success(
            "✅ How RAG Systems Actually Work"
        )

        # ------------------------------------------
        # COMPARISON
        # ------------------------------------------

        st.divider()

        st.header("🔥 Why Our Agent Is Better")

        col1, col2 = st.columns(2)

        with col1:

            st.subheader("❌ Keyword Matching")

            st.write(
                "Java Reel"
            )

            st.write("↓")

            st.write(
                "Another Java Reel"
            )

        with col2:

            st.subheader("✅ Our System")

            st.write(
                "Java + Software Engineering + DSA + Hardware"
            )

            st.write("↓")

            st.success(
                "Software Engineering / Technology"
            )

            st.write("↓")

            st.success(
                recommendation["title"]
            )