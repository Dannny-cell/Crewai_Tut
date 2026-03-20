🚀 Quick Start1. Clone & EnterBashgit clone [https://github.com/Dannny-cell/Crewai_Tut.git](https://github.com/Dannny-cell/Crewai_Tut.git)
cd research_blog_crew
2. Environment SynchronizationUsing the uv package manager:Bashuv sync
3. API ConfigurationCreate a .env file in the root directory:Ini, TOMLGROQ_API_KEY=your_api_key_here
MODEL=groq/llama-3.3-70b-versatile
🏃 ExecutionTo trigger the autonomous workflow:Bashcrewai run
The system will initialize the agents, execute the research phase, and generate a file named blog_post.txt in your project directory.⚙️ Customization & ScalingGoalPathChange TopicEdit inputs in src/research_blog_crew/main.pyTweak PersonalitiesModify config/agents.yamlAlter Output FormatUpdate expected_output in config/tasks.yaml
