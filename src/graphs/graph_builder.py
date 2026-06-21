from langgraph.graph import StateGraph,START,END
from src.llms.groqllm import GroqLLM
from src.states.blogstate import BlogState
from src.nodes.blognode import BlogNode

class GraphBuilder:
    def __init__(self,llm):
        self.llm = llm
        self.graph = StateGraph(BlogState)
    
    def build_topic_graph(self):
        """
        Build a graph for the blog generation of a topic.
        """

        self.blog_node_obj = BlogNode(self.llm)

        ##Nodes
        self.graph.add_node("title_creation",self.blog_node_obj.title_creation)
        self.graph.add_node("content_generator",self.blog_node_obj.content_generator)


        ##Edges
        self.graph.add_edge(START,"title_creation")
        self.graph.add_edge("title_creation","content_generator")
        self.graph.add_edge("content_generator",END)

        return self.graph
    
    def build_language_graph(self):
        """
        Build a graph for the blog generation in a specific language.
        
        """

        self.blog_node_obj = BlogNode(self.llm)

        ##Nodes
        self.graph.add_node("title_creation",self.blog_node_obj.title_creation)
        self.graph.add_node("content_generator",self.blog_node_obj.content_generator)
        self.graph.add_node("hindi_translation",self.blog_node_obj.hindi_translation)
        self.graph.add_node("french_translation",self.blog_node_obj.french_translation) 
        self.graph.add_node("route",self.blog_node_obj.route)


        ##Edges
        self.graph.add_edge(START,"title_creation")
        self.graph.add_edge("title_creation","content_generator")
        self.graph.add_edge("content_generator","route")

        ##Conditional Edges
        self.graph.add_conditional_edges(
            "route",
            self.blog_node_obj.route_decision,
            {
                "hindi": "hindi_translation",
                "french": "french_translation",
            }
        )

        self.graph.add_edge("hindi_translation",END)
        self.graph.add_edge("french_translation",END)
        return self.graph





    def setup_graph(self,usecase):
        if usecase == "topic":
            self.build_topic_graph()
        elif usecase == "language":
            self.build_language_graph()
        return self.graph.compile()
    
## Below code is for the langsmith langgraph studio
llm=GroqLLM().get_llm()

## get the graph
graph_builder=GraphBuilder(llm)
graph=graph_builder.build_topic_graph().compile()

