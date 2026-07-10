#----------------- Prompt Template UI -------------------------

import streamlit as st
from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

# Load environment variables
load_dotenv()

# Page Configuration
st.set_page_config(
    page_title="Movie Information Extractor",
    page_icon="🎬",
    layout="wide"
)

# LLM
model = ChatGroq(model="llama-3.3-70b-versatile")

# Prompt
prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
You are an expert Movie Information Extraction Assistant.

Your task is to analyze a movie description and extract all relevant information in a clear, well-structured format.

Guidelines:
- Carefully read the entire movie description before answering.
- Extract ONLY information explicitly mentioned in the text.
- Never assume or hallucinate missing details.
- If information is not available, write "Not Mentioned".
- Preserve all names, dates, ratings, and numerical values exactly as they appear.
- Keep the response concise, accurate, and easy to read.
- Use headings and bullet points.

Extract the following information whenever available:

## Movie Details
- Movie Title
- Genre
- Release Year
- Duration
- Language
- Country
- IMDb Rating
- Other Ratings

## Crew
- Director
- Writer(s)
- Producer(s)
- Music Composer
- Cinematographer
- Production Company

## Cast
List all actors mentioned.

## Story
- Plot
- Main Theme(s)
- Setting
- Important Locations

## Highlights
- Notable Features
- Awards or Recognition
- Interesting Facts

## Keywords
Provide 5–10 important keywords related to the movie.

## Quick Summary
Write a concise summary of the movie in 2–3 sentences that captures the main storyline and notable aspects.

Format the response using clear headings and bullet points.
"""
        ),
        (
            "human",
            """
Analyze the following text and extract all relevant information.

{paragraph}
"""
        ),
    ]
)

# UI
st.title("🎬 Movie Information Extractor")

paragraph = st.text_area(
    "Enter Movie Description",
    height=250,
    placeholder="Paste the movie description here..."
)

if st.button("Extract Information", use_container_width=True):

    if paragraph.strip():

        final_prompt = prompt.invoke(
            {
                "paragraph": paragraph
            }
        )

        with st.spinner("Extracting information..."):
            response = model.invoke(final_prompt)

        st.markdown("## Extracted Information")
        st.markdown(response.content)

    else:
        st.warning("Please enter a movie description.")