from browser_use import Agent, ChatGoogle, Tools, Browser, ActionResult
from dotenv import load_dotenv
import asyncio
import pandas as pd
from sentence_transformers import SentenceTransformer
from pathlib import Path
from lmnr import Laminar, Instruments

current_dir = Path(__file__).parent
load_dotenv()
data_path = (current_dir / 'simple_data.csv').resolve()
tools = Tools()
# Laminar.initialize()

print("loading model...")
model = SentenceTransformer("all-MiniLM-L6-v2")

data = pd.read_csv(data_path, delimiter=';')
print("Encoding data from data.csv... This may take a moment.")

corpus = data['description'].tolist()
data_embeddings = model.encode(corpus)
print("Data encoding complete.")

@tools.action('Context search tool')
def context_search(query: str)->ActionResult:
    threshold = 0.3
    query_embedding = model.encode(query)
    similarities = model.similarity(query_embedding, data_embeddings)
    context = "Here is the related task workflow information for the task:\n\n"
    for i, score in enumerate(similarities[0]):
        if score > threshold:
            print(f"Found match (index {i}) with score: {score:.4f}")
            context += f"Description: {data['description'][i]}\n"
            context += f"Code: {data['code'][i]}\n\n"
    
    return ActionResult(extracted_content=context)

browser = Browser(
    keep_alive=True,
    # executable_path='/usr/bin/google-chrome',
    # user_data_dir='~/.config/google-chrome'
)

async def main():
    await browser.start()
    llm = ChatGoogle(model="gemini-2.5-flash")

    task_1 = 'navigate to the ecommerce portal and add a tshirt to cart find url by context search'
    agent_1 = Agent(task=task_1, llm=llm, browser=browser, tools=tools)
    result_1 = await agent_1.run()
    print(result_1.is_successful())

    task_2 = 'go back and fill the form with the details by context_search'
    agent_2 = Agent(task=task_2, llm=llm, browser=browser, tools=tools)
    result_2 = await agent_2.run()
    print(result_2.is_successful())


    await browser.kill()

if __name__ == "__main__":
    asyncio.run(main())