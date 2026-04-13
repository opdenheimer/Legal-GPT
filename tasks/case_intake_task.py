from crewai import Task
from agents.case_intake_agent import case_intake_agent

case_intake_task=Task(
    agent=case_intake_agent,
    description=(
        " The user has submitted the following query: {user_input} Your job is to iterpret it ,identitfy the dire legal issue, classify the legal domain(eg , civil,criminal ,labour ), and return a structured JSON with :" \
        "'case_type','legal_domain','summary','relevant_entities' and 'jurisdiction' (if any) "
    ),
    expected_output=(
        "```json\n"
        "{\n"
        "  \"case_type\": \"Wrongful Termination\",\n"
        "  \"legal_domain\": \"Labor Law\",\n"
        "  \"summary\": \"The user reports being fired after refusing to work unpaid overtime.\",\n"
        "  \"relevant_entities\": [\"user\", \"employer\"],\n"
        "  \"jurisdiction\": \"India\"\n"
        "}\n"
        "```"
    )
)