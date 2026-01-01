import streamlit as st
import pandas as pd
import plotly.express as px
import datetime

# --- APP CONFIGURATION ---
st.set_page_config(page_title="My Future Vision", layout="wide")

# Custom Styling for Pinterest Colors
st.markdown("""
    <style>
    .stApp { background: #fdfcfb; }
    h1 { color: #ff4b4b; font-family: 'Arial'; }
    .stCheckbox { font-size: 20px; padding: 5px; }
    .card { background-color: white; padding: 20px; border-radius: 15px; box-shadow: 2px 2px 10px #eee; }
    </style>
    """, unsafe_allow_html=True)

# --- OFFLINE DATA LOGIC ---
if 'savings_data' not in st.session_state:
    st.session_state.savings_data = pd.DataFrame(columns=["Date", "Amount"])
if 'total_saved' not in st.session_state:
    st.session_state.total_saved = 0

# --- SLIDE SELECTION ---
page = st.sidebar.radio("Navigate Slides", [
    "Slide 1: My Vision", 
    "Slide 2: Uni Modules", 
    "Slide 3: My Reading List", 
    "Slide 4: The Process & Ticks",
    "Slide 5: Relationship & Trust",
    "Slide 6: Savings & Monthly Chart"
])

# --- SLIDE 1: VISION & CREATIVE GRAPH ---
if page == "Slide 1: My Vision":
    st.title("🌟 My Vision Board")
    col1, col2 = st.columns(2)
    with col1:
        st.header("My Main Goals")
        st.write("1. Study Hard (Uni)")
        st.write("2. Build My Body")
        st.write("3. Save Money Every Month")
        st.write("4. Read 5 English Books")
        st.write("5. Deepen Partner Trust")
    with col2:
        df_radar = pd.DataFrame(dict(r=[8, 7, 6, 5, 9], theta=['Uni','Body','Money','Books','Trust']))
        fig = px.line_polar(df_radar, r='r', theta='theta', line_close=True)
        fig.update_traces(fill='toself', fillcolor='rgba(255, 75, 75, 0.4)')
        st.plotly_chart(fig)

# --- SLIDE 2: UNI MODULES (Blank Slots) ---
elif page == "Slide 2: Uni Modules":
    st.title("🎓 Uni Modules Progress")
    st.write("Fill in your current modules below:")
    for i in range(1, 6):
        st.text_input(f"Module {i}:", placeholder="Type module name here...", key=f"uni_{i}")

# --- SLIDE 3: READING LIST (Blank Slots) ---
elif page == "Slide 3: My Reading List":
    st.title("📚 5 English Books Challenge")
    for i in range(1, 6):
        colA, colB = st.columns([3, 1])
        with colA:
            st.text_input(f"Book {i} Title:", key=f"book_{i}")
        with colB:
            st.checkbox("Completed", key=f"check_{i}")

# --- SLIDE 4: PROCESS & DAILY TICKS ---
elif page == "Slide 4: The Process & Ticks":
    st.title("✅ Daily Process Ticks")
    st.info("Mark any small thing you did today to complete your tasks!")
    
    st.checkbox("Studied hard for Uni")
    st.checkbox("Workout/Body Building")
    st.checkbox("Read a few pages")
    st.checkbox("Did something for my partner")
    st.checkbox("Saved money today")
    
    st.text_area("Note your progress today:", placeholder="I did a small thing to complete my task...")

# --- SLIDE 5: RELATIONSHIP & TRUST ---
elif page == "Slide 5: Relationship & Trust":
    st.title("❤️ Trust & Happiness")
    st.subheader("Building our future:")
    st.write("- 🤝 Build Trust through honesty")
    st.write("- 💖 Make my loving partner happy")
    st.text_area("Special memory or goal for today:", placeholder="Write something sweet...")
    st.slider("Happiness Level", 0, 100, 100)

# --- SLIDE 6: SAVINGS & MONTHLY CHART ---
elif page == "Slide 6: Savings & Monthly Chart":
    st.title("📈 Savings & Progress")
    
    amount = st.number_input("Add Money (Rs.):", min_value=0, step=100)
    if st.button("Add Rs. to Jar"):
        new_entry = pd.DataFrame({"Date": [datetime.date.today()], "Amount": [amount]})
        st.session_state.savings_data = pd.concat([st.session_state.savings_data, new_entry], ignore_index=True)
        st.session_state.total_saved += amount
        st.success(f"Added Rs. {amount} to your total!")

    st.metric("Total Saved Amount", f"Rs. {st.session_state.total_saved}/=")
    
    if not st.session_state.savings_data.empty:
        fig_savings = px.bar(st.session_state.savings_data, x="Date", y="Amount", title="Savings Activity")
        st.plotly_chart(fig_savings)
    
    st.divider()
    st.subheader("🗓️ Monthly Progress")
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    monthly_df = pd.DataFrame({"Month": months, "Completion %": [0]*12})
    st.line_chart(monthly_df.set_index("Month"))
