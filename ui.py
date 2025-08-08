import streamlit as st 
import requests
import google.generativeai as genai
genai.configure(api_key="AIzaSyDdgDonnZYmczQ2O2lOyQANccREj203_VU")
model=genai.GenerativeModel(model_name="gemini-2.0-flash")

st.title("📘Edtech Recommender")
selection=st.sidebar.selectbox("Choose the page",["Submit Learning Data","Recommendation","Feedback","chat tutor"])

if selection == "Submit Learning Data":
    st.header("Submit Learning form ")
    with st.form("submit form"):

        id=st.number_input("Enter user_id")
        topic=st.selectbox("Topic",["Algebra","Trigonometry","probability","Statistics","Calculus","Functions","Limits","Geometry","Derivatives","Linear Equations"])
        tp=st.slider("Enter time spent",1,100)
        qs=st.slider("Enter quiz score",0,100)
        pref=st.selectbox("Preference",["Visual","Text","Audio","interactive"])
        fb=st.text_area("Feedback")
        rate=st.slider("Ratings",0,5)

        sub=st.form_submit_button("Submit")
        if sub:
            data={
                "user_id":id,
                "topic":topic,
                "time_spent":tp,
                "quiz_score":qs,
                "preference":pref,
                "feedback":fb,
                "rating":rate
            }
            res=requests.post("http://127.0.0.1:8000/submit",json=data)
            st.success(res.json()["message"])

elif(selection=="Feedback"):
    st.header("Feedback Sentiment Analysis")
    feedback=st.text_area("Feedback: ")
    if st.button("submit feedback"):
        res=requests.post("http://127.0.0.1:8000/feedback",json={"feedback":feedback})
        st.write(res.json()["Feedback"])

elif(selection=="chat tutor"):
    st.header("📺AI Tutor ChatBot")
    prmt=st.text_input("Ask Your Doubts : ")
    chat=model.start_chat(history=[])
    if st.button("Clear the Doubts"):
        res=chat.send_message(prmt)
        st.write("Tutor Response")
        st.write(res.text)


elif selection == "Recommendation":
    st.header("Recommendation")
    userid = st.number_input("Enter the user id", min_value=1, step=1)
    if st.button("Recommend"):
        res = requests.get(f"http://127.0.0.1:8000/get_recommend/{userid}")
        response = res.json()
        st.write(response["recommand"])
        st.session_state.recommendations = response.get("recommand", [])

    if "recommendations" in st.session_state:
        topics = st.session_state.recommendations
        select_topic = st.selectbox("Select the recommended topic", topics)

        if st.button("Generate Questions"):
            prompt = f"Generate 5 practice questions for the topic: {select_topic}"
            response = model.generate_content(prompt)
            st.session_state.questions = response.text
            st.session_state.selected_topic = select_topic

    if "questions" in st.session_state:
        st.subheader(f"Generated Questions for {st.session_state.selected_topic}")
        st.write(st.session_state.questions)