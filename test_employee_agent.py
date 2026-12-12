
from agents.employee_agent import (
    classify_question,
    generate_answer
)

from database.db import (
    get_all_employees,
    get_highest_paid_employee,
    get_employee_count,
    get_employees_by_department,
    get_department_salary,
    get_employees_by_city,
    get_overall_average_salary,
    search_employee
)

import json


# ==========================================
# DATABASE ROUTER
# ==========================================

def execute_database_query(classification):

    intent = classification["intent"]

    department = classification.get("department", "")
    city = classification.get("city", "")
    search_term = classification.get("search_term", "")

    if intent == "highest_paid":

        return get_highest_paid_employee()

    elif intent == "all_employees":

        return get_all_employees()

    elif intent == "employee_count":

        return get_employee_count()

    elif intent == "department_employees":

        return get_employees_by_department(department)

    elif intent == "department_salary":

        return get_department_salary()

    elif intent == "city_employees":

        return get_employees_by_city(city)

    elif intent == "average_salary":

        return get_overall_average_salary()

    elif intent == "employee_search":

        return search_employee(search_term)

    elif intent == "unknown":

        return None

    else:

        raise ValueError(f"Unknown intent: {intent}")


# ==========================================
# TEST EMPLOYEE AGENT
# ==========================================

def test_employee_agent():

    print("\n===================================")
    print("       EMPLOYEE AI AGENT TEST")
    print("===================================")

    questions = [
        "Who is the highest-paid employee?",
        "Show all employees",
        "How many employees are there?",
        "Show IT department employees",
        "Give me department-wise salary details",
        "Show employees in Chennai",
        "What is the average salary?",
        "Find employee Arun"
    ]

    for question in questions:

        print("\n-----------------------------------")
        print("QUESTION:", question)

        try:

            # Step 1: Classify question
            classification = classify_question(question)

            print("\nINTENT CLASSIFICATION:")
            print(json.dumps(
                classification,
                indent=4
            ))

            # Step 2: Execute database query
            data = execute_database_query(classification)

            print("\nDATABASE RESULT:")
            print(data)

            # Step 3: Generate answer
            if data is None:

                answer = (
                    "Sorry, I can only answer "
                    "employee database questions."
                )

            else:

                answer = generate_answer(
                    question,
                    data
                )

            print("\nAI GENERATED ANSWER:")
            print(answer)

        except Exception as e:

            print("\nERROR:", str(e))


# ==========================================
# MAIN
# ==========================================

if __name__ == "__main__":

    test_employee_agent()
