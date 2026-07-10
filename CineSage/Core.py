# Prompt Template , Structured output


from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel
from typing import List , Optional
from langchain_core.output_parsers import PydanticOutputParser


model = ChatGroq(model="llama-3.3-70b-versatile")



#------------ Structured Output -----------------

# --------- Schema -----------------  
class Movie(BaseModel):
    title: str
    release_year : Optional[int]
    genre : List[str]
    director : Optional[str]
    cast : List[str]
    rating : Optional[float]
    summary : str    


# ------------------- Parser ----------------

parser = PydanticOutputParser(pydantic_object=Movie)

prompt = ChatPromptTemplate.from_messages(
    [(
        'system',"""
        Extract movie information from the paragraph 
        {format_instructions}
        """
    ),
    (
        "human","""
        {paragraph}
        """
    ),
    ]
)

para = input("Give Your paragraph : ")

final_prompt = prompt.invoke(
    {
      "paragraph" : para ,
      "format_instructions" : parser.get_format_instructions()
    }
)

response = model.invoke(final_prompt)
movie_data = parser.parse(response.content)

print(f"\n{movie_data}\n")






















#-------------------- Prompt Template---------------------

# prompt = ChatPromptTemplate.from_messages(
#     [
#      ("system",
#             """
# You are an expert Movie Information Extraction Assistant.

# Your task is to analyze a movie description and extract all relevant information in a clear, well-structured format.

# Guidelines:
# - Carefully read the entire movie description before answering.
# - Extract ONLY information explicitly mentioned in the text.
# - Never assume or hallucinate missing details.
# - If information is not available, write "Not Mentioned".
# - Preserve all names, dates, ratings, and numerical values exactly as they appear.
# - Keep the response concise, accurate, and easy to read.
# - Use headings and bullet points.

# Extract the following information whenever available:

# ## Movie Details
# - Movie Title
# - Genre
# - Release Year
# - Duration
# - Language
# - Country
# - IMDb Rating
# - Other Ratings

# ## Crew
# - Director
# - Writer(s)
# - Producer(s)
# - Music Composer
# - Cinematographer
# - Production Company

# ## Cast
# List all actors mentioned.

# ## Story
# - Plot
# - Main Theme(s)
# - Setting
# - Important Locations

# ## Highlights
# - Notable Features
# - Awards or Recognition
# - Interesting Facts

# ## Keywords
# Provide 5–10 important keywords related to the movie.

# ## Quick Summary
# Write a concise summary of the movie in 2–3 sentences that captures the main storyline and notable aspects.

# Format the response using clear headings and bullet points.
# """
#     ),
#    (
#      "human",
#             """
# Analyze the following text and extract all relevant information.


# {paragraph}
#             """  )
#    ]
# )

# para = input("Give Your paragraph : ")

# final_prompt = prompt.invoke(
#     {
#       "paragraph" : para  
#     }
# )

# response = model.invoke(final_prompt)

# print(response.content)