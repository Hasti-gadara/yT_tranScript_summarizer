import streamlit as st
from transcript import extract_video_id, get_transcript_text
from summarizer import generate_summary

st.set_page_config(page_title="YouTube Summarizer", page_icon="📺")

st.title("📺 YouTube Video Summarizer")
st.markdown("Extract insights from any YouTube video in seconds.")

youtube_url = st.text_input("Enter YouTube Video URL:", placeholder="https://www.youtube.com/watch?v=...")

if st.button("Summarize"):
    if youtube_url:
        video_id = extract_video_id(youtube_url)
        
        if video_id:
            with st.spinner("Fetching transcript..."):
                transcript = get_transcript_text(video_id)
            
            if not transcript.startswith("Error"):
                st.success("Transcript extracted!")
                
                with st.spinner("Generating summary..."):
                    summary = generate_summary(transcript)
                
                st.subheader("Summary")
                st.write(summary)
                
                with st.expander("Show Full Transcript"):
                    st.write(transcript)
            else:
                st.error(transcript)
        else:
            st.error("Invalid YouTube URL.")
    else:
        st.warning("Please enter a URL.")