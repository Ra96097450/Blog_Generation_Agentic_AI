from langchain_core.prompts import ChatPromptTemplate
from src.states.blogstate import BlogState

class BlogNode:
    def __init__(self,llm):
        self.llm = llm

    def title_creation(self,state:BlogState):
        prompt=    """
                   You are an expert blog content writer. Use Markdown formatting. Generate
                   a blog title for the {topic}. This title should be creative and SEO friendly

                   """
       

        response = self.llm.invoke(prompt.format(topic=state["topic"]))
        return{"blog":{"title":response.content}}
    

    def content_generator(self,state:BlogState):
        if "topic" in state and state["topic"]:
            prompt = """You are expert blog writer. Use Markdown formatting.
            Generate a detailed blog content with detailed breakdown for the {topic}"""

        response = self.llm.invoke(prompt.format(topic=state["topic"]))
        return{"blog":{"title":state["blog"]["title"],"content":response.content}}