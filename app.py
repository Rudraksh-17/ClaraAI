import streamlit as st
import whisper
import subprocess
import json
import os

st.title("Clara AI Onboarding Pipeline")

st.write("Upload an audio file (.wav/.mp3) or transcript (.txt)")

uploaded_file = st.file_uploader(
    "Upload File",
    type=["wav", "mp3", "txt"]
)

if uploaded_file:

    file_type = uploaded_file.name.split(".")[-1]

    transcript_text = ""

    # TEXT FILE
    if file_type == "txt":
        transcript_text = uploaded_file.read().decode("utf-8")

    # AUDIO FILE
    elif file_type in ["wav", "mp3"]:

        st.write("Transcribing audio with Whisper...")

        model = whisper.load_model("base")

        with open("temp_audio", "wb") as f:
            f.write(uploaded_file.read())

        result = model.transcribe("temp_audio")

        transcript_text = result["text"]

    st.subheader("Transcript")

    st.write(transcript_text)

    # Run pipeline
    if st.button("Run Clara Pipeline"):

        subprocess.run(["python", "run_pipeline.py"])

        st.success("Pipeline completed!")

        # ----------------------
        # SHOW OUTPUT FILES
        # ----------------------

        base_dir = os.path.dirname(__file__)

        agent_v1_path = os.path.join(base_dir, "output", "agent_v1.json")
        agent_v2_path = os.path.join(base_dir, "output", "agent_v2.json")
        changelog_path = os.path.join(base_dir, "output", "changelog.json")
        prompt_path = os.path.join(base_dir, "output", "agent_prompt.txt")

        # Agent v1
        if os.path.exists(agent_v1_path):
            st.subheader("Agent v1 Configuration")

            with open(agent_v1_path) as f:
                st.json(json.load(f))

        # Agent v2
        if os.path.exists(agent_v2_path):
            st.subheader("Agent v2 Configuration")

            with open(agent_v2_path) as f:
                st.json(json.load(f))

        # Changelog
        if os.path.exists(changelog_path):
            st.subheader("Change Log")

            with open(changelog_path) as f:
                st.json(json.load(f))

        # Prompt
        if os.path.exists(prompt_path):
            st.subheader("Generated Agent Prompt")

            with open(prompt_path) as f:
                st.text(f.read())