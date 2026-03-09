import streamlit as st
import time
from src.llm_client import (
    get_available_models, stream_chat, get_model_info, benchmark
)

st.set_page_config(
    page_title="Local LLM Chat",
    page_icon="🤖",
    layout="wide"
)

#------Sidebar----------
st.sidebar.title("Settings")

#------Model selector-------
models=get_available_models()
if not models:
    st.error("No Ollama models found. Run `ollama pull llama3.2` in your terminal.")
    st.stop()

selected_model = st.sidebar.selectbox("Model", models)

# Model info
with st.sidebar.expander("Model Info"):
    info = get_model_info(selected_model)
    st.json(info)

# System prompt
st.sidebar.subheader("System prompt")
system_presets = {
    "Default Assistant":     "You are a helpful, concise assistant.",
    "Data Science Tutor":    "You are an expert data scientist and ML engineer. Explain concepts clearly with practical examples and code where relevant.",
    "Code Reviewer":         "You are a senior Python engineer. Review code for correctness, efficiency, and best practices. Be direct and specific.",
    "Socratic Teacher":      "You are a Socratic tutor. Never give direct answers. Instead guide the user to discover answers themselves through questions.",
    "ELI5":                  "Explain everything as if the user is 5 years old. Use simple words, analogies, and examples from everyday life.",
    "Custom":                "",
}

preset = st.sidebar.selectbox("Preset", list(system_presets.keys()))

if preset == "Custom":
    system_prompt = st.sidebar.text_area("Write your system prompt", height = 120)
else:
    system_prompt = system_presets[preset]
    st.sidebar.text_area("Active system prompt", value=system_prompt,
                         height=120, disabled=True)
    
# Parameters
st.sidebar.subheader("Parameters")
temperature = st.sidebar.slider("Temperature", 0.0, 2.0, 0.7, 0.1,
                                 help="Higher = more creative. Lower = more focused.")

# Benchmark
st.sidebar.subheader("Benchmark")
if st.sidebar.button("⚡ Run Speed Test"):
    with st.spinner("Benchmarking..."):
        result = benchmark(selected_model)
    st.sidebar.metric("Words/sec", result["words_per_sec"])
    st.sidebar.metric("Response time", f"{result['elapsed_seconds']}s")

# Clear chat
if st.sidebar.button("🗑️ Clear Chat"):
    st.session_state.messages = []
    st.rerun()

#------Main chat interface------
st.title("LOCAL LLM CHAT")
st.caption(f"Running **{selected_model}** locally via Ollama — no internet, no API costs")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Chat input
if prompt := st.chat_input("Message the model..."):

    # Add user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Stream assistant response
    with st.chat_message("assistant"):
        start_time   = time.time()
        response_box = st.empty()
        full_response = ""
        word_count    = 0

        for chunk in stream_chat(
            model=selected_model,
            messages=st.session_state.messages,
            system_prompt=system_prompt,
            temperature=temperature
        ):
            full_response += chunk
            word_count     = len(full_response.split())
            elapsed        = time.time() - start_time
            wps            = round(word_count / elapsed, 1) if elapsed > 0 else 0
            response_box.markdown(
                full_response + f"\n\n`⚡ {wps} words/sec`"
            )

        # Final response without the metric suffix
        elapsed   = round(time.time() - start_time, 2)
        wps_final = round(word_count / elapsed, 1) if elapsed > 0 else 0
        response_box.markdown(full_response)
        st.caption(f"⚡ {wps_final} words/sec  •  {word_count} words  •  {elapsed}s")

    # Save assistant response
    st.session_state.messages.append({
        "role":    "assistant",
        "content": full_response
    })