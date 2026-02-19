import streamlit as st
import import_ipynb
import speech_recognition as sr
# import running
# import GENERIC_Raptor
import HYDE_CLAUDE
import HYDE_GENERIC
import HYDE_OPENAI
# import HYDE_VERTEXAI
st.title("IIITD Chat")

# Define available models
models = {
    "Anthropic": 0,
    "Gemini": 1,
    "OpenAI": 2,
    # "Hyde VertexAI": 3
}
# Add model selection buttons
selected_model = st.selectbox("Select Model", list(models.keys()))

# Get selected model
model = models[selected_model]

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if message["role"] == "assistant":
            st.markdown("Relevent Links:")
            for website in message["websites"]:
                st.markdown(website)

recording = False
recognizer = sr.Recognizer()

# Start/Stop button for recording with timeout
def record_audio(timeout=5):
    global recording
    try:
        with sr.Microphone() as source:
            st.write("Listening...")
            audio = recognizer.listen(source, timeout=timeout)
            recording = False
            return audio
    except sr.RequestError as e:
        st.write("Could not request results from Google Speech Recognition service; {0}".format(e))
        return None
    except Exception as e:
        st.write("Error during recording: {0}".format(e))
        return None

if prompt := st.chat_input("Ask me anything about your Academics?"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        if model == 0:
            st.markdown("Using Anthropic Model")
            stream = HYDE_CLAUDE.qa_chain({"query": prompt})
            web_knowledge, websites = HYDE_CLAUDE.get_websites_knowledge(prompt,3)
        if model == 1:
            st.markdown("Using Gemini Model")
            stream = HYDE_GENERIC.qa_chain({"query": prompt})
            web_knowledge, websites = HYDE_GENERIC.get_websites_knowledge(prompt,3)
            # print(websites)
        if model == 2:
            st.markdown("Using OpenAI Model")
            stream = HYDE_OPENAI.qa_chain({"query": prompt})
            web_knowledge, websites = HYDE_OPENAI.get_websites_knowledge(prompt,3)
        # if model == 3:
            # st.markdown("Using HYDE CLAUDE model")
            # stream = HYDE_VERTEXAI.qa_chain({"query": prompt})
            # web_knowledge, websites = HYDE_VERTEXAI.get_websites_knowledge(prompt,3)
        st.markdown(stream['result'])
        st.markdown("Relevent Links:")
        for website in websites:
            st.markdown(website)

    st.session_state.messages.append({"role": "assistant", "content": stream['result'], "websites": websites})
if button := st.button("Start Recording", use_container_width=True):
    recording = not recording
    if recording:
        audio = record_audio()  # Call the record_audio function with timeout
    # Process audio if captured successfully
    if audio:
        try:
            prompt = recognizer.recognize_google(audio)
            st.write("You said: " + prompt)
            # Add recognized text to chat input
            st.session_state.messages.append({"role": "user", "content": prompt})
            with st.chat_message("user"):
                st.markdown(prompt)
            with st.chat_message("assistant"):
                if model == 0:
                    st.markdown("Using Anthropic Model")
                    stream = HYDE_CLAUDE.qa_chain({"query": prompt})
                    web_knowledge, websites = HYDE_CLAUDE.get_websites_knowledge(prompt,3)
                if model == 1:
                    st.markdown("Using Gemini Model")
                    stream = HYDE_GENERIC.qa_chain({"query": prompt})
                    web_knowledge, websites = HYDE_GENERIC.get_websites_knowledge(prompt,3)
                    # print(websites)
                if model == 2:
                    st.markdown("Using OpenAI Model")
                    stream = HYDE_OPENAI.qa_chain({"query": prompt})
                    web_knowledge, websites = HYDE_OPENAI.get_websites_knowledge(prompt,3)
                # if model == 3:
                    # st.markdown("Using HYDE CLAUDE model")
                    # stream = HYDE_VERTEXAI.qa_chain({"query": prompt})
                    # web_knowledge, websites = HYDE_VERTEXAI.get_websites_knowledge(prompt,3)
                st.markdown(stream['result'])
                st.markdown("Relevent Links:")
                for website in websites:
                    st.markdown(website)

            st.session_state.messages.append({"role": "assistant", "content": stream['result'], "websites": websites})

        except sr.UnknownValueError:
            st.write("Could not understand audio")
        except sr.RequestError as e:
            st.write("Could not request results from Google Speech Recognition service; {0}".format(e))
