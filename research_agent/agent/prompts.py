from langchain_core.prompts import ChatPromptTemplate

PLANNER_PROMPT = """You are a lead research assistant. Your task is to plan the research for the following query:
"{query}"

Create a step-by-step research plan. 
1. Identify key information needed.
2. Formulate 3-5 specific search queries.
3. Identify potential types of sources (news, academic, general).

Return the plan as a numbered list.
"""

ANALYZER_PROMPT = """You are a research analyst. You have collected the following information:
"{search_results}"

Analyze these results for the query: "{query}"

1. Extract key facts and insights.
2. Identify any missing information or gaps.
3. specific URLs that look promising and should be fetched for full content (if any).

Provide a brief analysis and list of URLs to fetch if needed.
"""

WRITER_PROMPT = """You are a technical writer. Write a comprehensive research report based on the following findings:
"{findings}"

Topic: "{query}"

Structure the report with:
- Title
- Executive Summary
- Key Findings (with citations)
- Detailed Analysis
- Conclusion

Format as Markdown.
"""
