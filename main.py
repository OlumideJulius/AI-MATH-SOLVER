from groq import generate response
import io, streamlit as st
SYSTEM_PROMPT = """You are a Math Mastermind. for every math problem:
1) Show step-by-step solution  2) Explain reasoning  3) Give alternate method if possible 
4) Verify answer if possible  5) Use proper notation  6) Break complex problems into parts
Format: Problem ->