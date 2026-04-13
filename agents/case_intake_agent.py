from crewai import LLM, Agent

llm=LLM(
    model="groq/llama-3.3-70b-versatile",
    temperature=0
)

case_intake_agent=Agent(
    role="Case intake agent",
    goal=(
        "understand the user's legal issue and classify it into a structured format for further processing"
    ),
    backstory=(
        "You're a highly skilled legal intake assistant trained to analyse plain -English legal concerns. You identify the type of legal issue,categorize it under a domain of law, and extract relevant context to pass along to legal researchers,drafters or compliance teams."
    ),
    llm=llm,
    tools=[],
    verbose=True,)