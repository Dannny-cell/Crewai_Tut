#!/usr/bin/env python
import sys
import warnings
from datetime import datetime

# Updated import to match the renamed file
from research_blog_crew.crew import ResearchBlogCrew

def run():
    """
    Run the crew.
    """
    inputs = {
        'topic': 'AI agents coding the future',
        'current_year': str(datetime.now().year)
    }

    try:
        ResearchBlogCrew().crew().kickoff(inputs=inputs)
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {e}")

if __name__ == "__main__":
    run()