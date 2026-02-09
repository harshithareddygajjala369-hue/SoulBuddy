import streamlit as st
import time

# --- PAGE CONFIG ---
st.set_page_config(
    page_title="SoulBuddy", 
    page_icon="🌱", 
    layout="centered",
    initial_sidebar_state="expanded"
)

# --- SESSION STATE INITIALIZATION ---
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "user_name" not in st.session_state:
    st.session_state.user_name = ""
if "messages" not in st.session_state:
    st.session_state.messages = []

# --- MOOD DATA & QUOTES ---
mood_data = {
    "Anxious": "Take a deep breath. 'Quiet minds cannot be perplexed or frightened but go on in fortune or misfortune at their own private pace.' — Robert Louis Stevenson",
    "Sad": "It's okay to not be okay. 'Hard times help to create a diamond. Don't give up.' — Hope Kiwanuka",
    "Stressed": "Pause for a moment. 'Within you, there is a stillness and a sanctuary to which you can retreat at any time.' — Hermann Hesse",
    "Lonely": "You are more connected than you feel. 'The sun is alone too, but it still shines.'",
    "Happy": "Radiate that energy! 'Happiness is not something ready-made. It comes from your own actions.' — Dalai Lama",
    "Unmotivated": "Just start with one small thing. 'Small steps in the right direction can turn out to be the biggest steps of your life.'"
}

# --- AUTHENTICATION PAGES ---
def auth_page():
    st.title("SoulBuddy 🌱")
    st.markdown("### *Your companion for mental well-being*")
    
    choice = st.radio("Select Action", ["Login", "Sign Up"], horizontal=True)
    
    if choice == "Login":
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        if st.button("Login"):
            if username: # Basic logic for demo
                st.session_state.logged_in = True
                st.session_state.user_name = username
                st.rerun()
            else:
                st.error("Please enter a username.")
                
    else:
        st.subheader("Create a New Account")
        new_user = st.text_input("Choose Username")
        new_pw = st.text_input("Choose Password", type="password")
        if st.button("Sign Up"):
            st.success("Account created successfully! Please switch to Login.")

# --- MAIN APP INTERFACE ---
if not st.session_state.logged_in:
    auth_page()
else:
    # Sidebar Navigation
    st.sidebar.title(f"Welcome, {st.session_state.user_name}!")
    page = st.sidebar.selectbox("Navigate to", ["Mood Tracker", "SoulChat", "Zen Timer"])
    
    if st.sidebar.button("Logout"):
        st.session_state.logged_in = False
        st.session_state.messages = [] # Clear chat on logout
        st.rerun()

    # --- MOOD TRACKER PAGE ---
    if page == "Mood Tracker":
        st.title("How are you feeling, {}?".format(st.session_state.user_name))
        st.write("Click on the mood that describes you best right now.")
        
        cols = st.columns(3)
        moods = list(mood_data.keys())
        
        for i, mood in enumerate(moods):
            with cols[i % 3]:
                if st.button(mood, use_container_width=True):
                    st.session_state.current_quote = mood_data[mood]
        
        if "current_quote" in st.session_state:
            st.divider()
            st.info(st.session_state.current_quote)

    # --- SOULCHAT PAGE ---
    elif page == "SoulChat":
        st.title("SoulChat 💬")
        st.caption("A safe space to vent and receive support.")

        # Display Chat History
        for message in st.session_state.messages:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])

        # Chat Input
        if prompt := st.chat_input("Tell me what's on your mind..."):
            # User Message
            st.session_state.messages.append({"role": "user", "content": prompt})
            with st.chat_message("user"):
                st.markdown(prompt)

            # Assistant Logic
            with st.chat_message("assistant"):
                response = "I'm listening. That sounds like a lot to carry. Remember to be patient with yourself while you navigate these emotions."
                
                # Contextual keywords
                low_prompt = prompt.lower()
                if any(word in low_prompt for word in ["sad", "lonely", "hurt", "crying"]):
                    response = "I'm so sorry you're feeling this way. It's okay to feel sad. Please remember that you are valued and your feelings are valid."
                elif any(word in low_prompt for word in ["angry", "mad", "frustrated"]):
                    response = "It's natural to feel frustrated. Try to take three deep breaths with me. Have you tried writing down what's bothering you?"
                
                st.markdown(response)
                st.session_state.messages.append({"role": "assistant", "content": response})

    # --- ZEN TIMER PAGE ---
    elif page == "Zen Timer":
        st.title("Zen Timer 🧘")
        st.write("Find your center. Choose a duration for your meditation or breathing session.")
        
        duration = st.slider("Select Minutes", min_value=1, max_value=20, value=5)
        
        if st.button("Start Session"):
            total_seconds = duration * 60
            progress_bar = st.progress(0)
            timer_display = st.empty()
            
            for remaining in range(total_seconds, -1, -1):
                mins, secs = divmod(remaining, 60)
                timer_display.subheader(f"Time Remaining: {mins:02d}:{secs:02d}")
                
                # Update progress
                progress = 1 - (remaining / total_seconds)
                progress_bar.progress(progress)
                
                # Breathing cues
                if remaining % 8 >= 4:
                    st.write("Exhale slowly...")
                else:
                    st.write("Inhale deeply...")
                
                time.sleep(1)
                st.rerun() if remaining == 0 else None # Force refresh at end
            
            st.balloons()
            st.success("Wonderful. Take this feeling of peace with you into the rest of your day.")
