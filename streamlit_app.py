import streamlit as st
from backend import analyze_fitness_text

st.set_page_config(
    page_title="🏋️ UGYM AI Assistant",
    page_icon="💪",
    layout="wide"
)

st.title("🏋️ UGYM AI Assistant")
st.write("Get professional gym training, diet & body transformation guidance")

user_input = st.text_area(
    "📝 Describe your goal, body type, or problem",
    placeholder=(
        "Example:\n"
        "Age 24, male, 72kg, want fat loss and lean muscle.\n"
        "Beginner, 5 days gym.\n"
        "Suggest workout + diet."
    )
)

if st.button("🔍 Get Fitness Advice"):
    if user_input.strip():
        with st.spinner("Analyzing fitness goals..."):
            result = analyze_fitness_text(user_input)
            st.success("✅ Personalized Gym Guidance Ready")
            st.markdown(result)
    else:
        st.warning("Please enter your fitness details.")
