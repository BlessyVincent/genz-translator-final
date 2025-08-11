import os
import json
from langchain.llms import OpenAI
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
from dotenv import load_dotenv

load_dotenv()

# Load slang dictionary
with open("slang_dict.json", "r") as f:
    slang_dict = json.load(f)

# Initialize OpenAI LLM
llm = OpenAI(openai_api_key=os.getenv("OPENAI_API_KEY"), model_name="gpt-3.5-turbo-instruct")

# Define prompt template
template = PromptTemplate(
    input_variables=["genz_text"],
    template="Translate the following Gen-Z slang sentence into clear, formal English:\n\n'{genz_text}'\n\nFormal English translation:",
)

llm_chain = LLMChain(prompt=template, llm=llm)

def translate_slang_to_english(genz_text):
    # Normalize slang words from dictionary
    words = genz_text.lower().split()
    normalized_text = ' '.join([slang_dict.get(word, word) for word in words])

    # Translate with LLM using the updated invoke method
    response = llm_chain.invoke({"genz_text": normalized_text})
    return response['text'].strip()

# Interactive test
if __name__ == "__main__":
    input_text = input("Enter Gen-Z slang: ")
    translation = translate_slang_to_english(input_text)
    print(f"\nFormal English: {translation}")
