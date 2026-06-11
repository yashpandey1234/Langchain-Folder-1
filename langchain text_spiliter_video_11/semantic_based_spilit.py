from groq import Groq
from dotenv import load_dotenv
import json

load_dotenv()

client = Groq()

def groq_semantic_chunker(text: str) -> list[str]:
    prompt = f"""Split the following text into semantically meaningful chunks.
Each chunk should contain sentences related to the same topic.
Return ONLY a JSON array of strings. No explanation, no markdown, no extra text.

Example output format:
["chunk one text here.", "chunk two text here."]

Text to split:
{text}"""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",  # ✅ working model
        messages=[{"role": "user", "content": prompt}],
        temperature=0
    )
    
    raw = response.choices[0].message.content.strip()
    
    # backticks hain toh clean karo
    raw = raw.replace("```json", "").replace("```", "").strip()
    
    chunks = json.loads(raw)
    return chunks


# ---- Main ----
sample = """
Farmers were working hard in the fields, preparing the soil and planting seeds for the next season. The sun was bright, and the air smelled of earth and fresh grass. The Indian Premier League (IPL) is the biggest cricket league in the world. People all over the world watch the matches and cheer for their favourite teams.
Terrorism is a big danger to peace and safety. It causes harm to people and creates fear in cities and villages. When such attacks happen, they leave behind pain and sadness. To fight terrorism, we need strong laws, alert security forces, and support from people who care about peace and safety.
"""

chunks = groq_semantic_chunker(sample)

print(f"Total chunks: {len(chunks)}\n")
for i, chunk in enumerate(chunks):
    print(f"Chunk {i+1}:\n{chunk}\n")