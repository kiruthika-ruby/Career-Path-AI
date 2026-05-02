import streamlit as st

# This sets the name on the browser tab
st.set_page_config(page_title="AI Career Guide")

# This is the big heading on the page
st.title("🚀 Career Path AI")
st.write("Hello! I am your AI assistant. Tell me what you love, and I will help you!")

# This creates a box for the user to type in
interest = st.text_input("What subject are you most passionate about in your academic journeys?")

# This happens when they click the button
if st.button("Discover My Career! ✨"):
    if interest:
        st.balloons()
        
        # Making the answer lowercase so it's easier to check
        subject = interest.lower()

        if "math" in subject or "data" in subject:
            st.success("🎯 Career Path: Data Scientist")
            st.write("Since you like logical thinking, you'd be great at finding patterns in data!")
        
        elif "network" in subject or "internet" in subject:
            st.success("🌐 Career Path: Network Engineer")
            st.write("You could be the person who keeps the world connected and secure!")
            
        elif "code" in subject or "python" in subject:
            st.success("💻 Career Path: Software Developer")
            st.write("You have the soul of a builder! Keep creating apps like this.")
            
        else:
            st.success("🚀 Career Path: Future Tech Leader")
            st.write(f"Learning {interest} is a great foundation for any tech career!")
            
    else:
        st.warning("Please type a subject first!")