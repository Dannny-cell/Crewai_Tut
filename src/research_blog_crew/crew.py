from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task

@CrewBase
class ResearchBlogCrew():
    
    # Path to your config files
    agents_config = "config/agents.yaml"
    tasks_config = "config/tasks.yaml"
    
    #---------------Agents---------------
    @agent
    def report_generator(self) -> Agent:
        return Agent(
            config=self.agents_config['report_generator'],
            name="Report Generator",
        )
    
    @agent
    def blog_writer(self) -> Agent:
        return Agent(
            config=self.agents_config['blog_writer'],
            name="Blog Writer",
        )
        
    #---------------Tasks---------------
    @task
    def report_task(self) -> Task:
        return Task(
            config=self.tasks_config['report_task'],
            agent=self.report_generator(),
        )

    @task
    def blog_post_task(self) -> Task:
        return Task(
            config=self.tasks_config['blog_post_task'],
            agent=self.blog_writer(),
            output_file="blog_post.txt",
        )
        
    #--------------Crew---------------
    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=self.agents, 
            tasks=self.tasks,   
            process=Process.sequential,
            verbose=True
        )