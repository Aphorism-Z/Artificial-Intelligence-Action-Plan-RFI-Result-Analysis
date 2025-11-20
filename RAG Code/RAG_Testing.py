import os
from dotenv import load_dotenv
load_dotenv()

import json

import asyncio
from llama_index.core.agent.workflow import FunctionAgent
from llama_index.llms.openai import OpenAI

import shutil

from pathlib import Path

categories = [
    "Hardware and Chips",
    "Data Centers",
    "Energy Consumption & Efficiency",
    "Model Development",
    "Open Source Development",
    "Private/Gov Application Use",
    "Model Explainability & Assurance",
    "Cybersecurity",
    "Data Privacy & Security Lifecycle",
    "AI Model Attack Security",
    "Risk Management",
    "Regulation & Governance",
    "Technical & Safety Standards",
    "National Security & Defense",
    "Research & Development",
    "Education & Workforce",
    "Innovation & Competition",
    "Intellectual Property",
    "Procurement Policies",
    "International Collaboration",
    "Export Controls"
]

# Turn the list into a formatted string
category_list_str = "\n".join(f"- {cat}" for cat in categories)

# Create an enhanced workflow with both tools
agent = FunctionAgent(
    llm=OpenAI(model="gpt-4o"),
    system_prompt = f"""You are an AI assistant helping analyze public feedback collected by the U.S. government about the development of an Artificial Intelligence (AI) Action Plan ("Plan").

    Here is the context:
    - The Plan was created by the federal government to define policy actions that support U.S. leadership in AI.
    - Public responses were collected and categorized into sectors: Academia, Individual, Industry-professional-scientific association, Non-federal government, Nonprofit, PrivateSector.
    - The goal is to understand what adjustments should be made to the Plan based on public concerns or suggestions.

    Ignore any boilerplate language, introductory statements, or copied text describing the Plan’s purpose.

    Focus only on the original responses and classify them into **21 AI categories**.
    Here are the exact categories: {category_list_str}""",
)

# Now we can ask questions about the documents
async def main():
    # Run the agent
    data_dir = Path(__file__).parent / "full_data"
    output_dir = Path(__file__).parent / "output"
    output_file = output_dir / "llm_tags.json"

    # Size threshold in bytes (500 KB = 500 * 1024)
    size_threshold = 500 * 1024

    # Destination folder
    destination_folder = Path("large_files")
    destination_folder.mkdir(exist_ok=True)  # create folder if it doesn't exist
  
    doc_results = {}
    if output_file.exists():
        with open(output_file, "r") as f:
            doc_results = json.load(f)
      
    sample_file = "full_datalist.json"
    with open(sample_file, "r") as f:
        samples = json.load(f)
  
    for sector, filenames in samples.items():
        for filename in filenames:
            if filename in doc_results:
                continue
          
            file = data_dir / sector / filename
            if not file.exists():
                print(f"File {file} not found.")
                continue
            
            # Check size and move
            if file.stat().st_size > size_threshold:
                new_location = destination_folder / file.name
                shutil.move(str(file), str(new_location))
                print(f"Moved {file.name} to {destination_folder}/")
                continue
          
            with open(file, "r") as f:
                print(f"Analyzing {filename}...")
                text = f.read()
                prompt = f"""
                You are given a document. Your task is to classify it into the most relevant categories from the list provided in the system prompt.

                Your task is to:
                1. Categorize this document into one or more of the 21 predefined categories provided in the system prompt.
                2. For each assigned category, return the following:
                - Category: The name of the category
                - Explanation: Provide full, detailed, and specific explanation of why this category was selected, based on the content of the document
                - Proposed Action: If the document includes a clear recommendation, suggestion, or proposed action related to this category, include it. Otherwise, omit this section.
                3. Do **not** assign a category if it is only mentioned once or superficially.
                4. Your explanations must be grounded in the actual content of the document.

                === Document Start ===
                {text}
                === Document End ===
                """

                response = await agent.run(prompt)
                response_lines = str(response).strip().splitlines()
                doc_results[filename] = [line.strip() for line in response_lines if line.strip()]

            with open(output_file, "w", encoding="utf-8") as f:
                json.dump(doc_results, f, indent=2, ensure_ascii=False)

    print("✅ Results saved to classification_results.json")

# Run the agent
if __name__ == "__main__":
    asyncio.run(main())