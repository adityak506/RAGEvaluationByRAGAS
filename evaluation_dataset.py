"""
Evaluation questions for the NovaTech sample knowledge base.

IMPORTANT FOR INSTRUCTORS:
If you replace the documents in data/, update these questions and
ground-truth answers so they still match the new knowledge base.

Each item uses the field names expected by the current RAGAS API:
  - question   → becomes user_input
  - ground_truth → becomes reference
"""

EVALUATION_QUESTIONS = [
    # --- Direct factual questions ---
    {
        "question": "Where is NovaTech Solutions headquartered?",
        "ground_truth": "NovaTech Solutions is headquartered in Austin, Texas.",
    },
    {
        "question": "Who is the CEO of NovaTech Solutions?",
        "ground_truth": "Maya Chen is the CEO of NovaTech Solutions.",
    },
    {
        "question": "How many PTO days do full-time employees receive each calendar year?",
        "ground_truth": "Full-time employees receive 20 days of Paid Time Off (PTO) per calendar year.",
    },
    {
        "question": "How many sick days do full-time employees receive each year?",
        "ground_truth": "Full-time employees receive 10 sick days per calendar year.",
    },
    {
        "question": "What is the one-time home office stipend for remote and hybrid employees?",
        "ground_truth": "Remote and hybrid employees receive a one-time home office stipend of $750.",
    },
    {
        "question": "What minimum download speed is required for remote and hybrid employees?",
        "ground_truth": "Remote and hybrid employees must maintain a minimum download speed of 50 Mbps.",
    },
    {
        "question": "What percentage of the employee-only medical premium does NovaTech pay?",
        "ground_truth": "NovaTech pays 80% of the employee-only medical premium.",
    },
    {
        "question": "What is the annual learning stipend for full-time employees?",
        "ground_truth": "Every full-time employee receives an annual learning stipend of $1,200.",
    },
    {
        "question": "What is the minimum password length required by NovaTech's IT security policy?",
        "ground_truth": "Passwords must be at least 12 characters long.",
    },
    {
        "question": "What email address should employees use to report security incidents?",
        "ground_truth": "Suspected security incidents must be reported to security@novatech.example.",
    },
    {
        "question": "What is the gift value threshold that must be declined or reported to People Operations?",
        "ground_truth": "Any gift valued above $75 must be declined or reported to People Operations for approval.",
    },
    {
        "question": "What is the standard hotel nightly cap in most U.S. cities?",
        "ground_truth": "The standard hotel nightly cap is $220 in most U.S. cities.",
    },
    # --- Multi-part / multi-context questions ---
    {
        "question": "How much paid parental leave do primary caregivers and secondary caregivers receive?",
        "ground_truth": (
            "NovaTech provides 12 weeks of paid parental leave for primary caregivers "
            "and 6 weeks for secondary caregivers."
        ),
    },
    {
        "question": "What are NovaTech's three available work arrangements?",
        "ground_truth": (
            "NovaTech offers office-based, hybrid, and fully remote work arrangements."
        ),
    },
    {
        "question": "What are the target annual bonus percentages for individual contributors and managers?",
        "ground_truth": (
            "Individual contributors have a target bonus of 8% of base salary, "
            "and managers have a target bonus of 12% of base salary."
        ),
    },
    {
        "question": "How much notice is required for PTO of 1–2 days versus 3 or more days?",
        "ground_truth": (
            "Employees must request PTO at least 5 business days in advance for 1 or 2 days, "
            "and at least 10 business days in advance for 3 or more days."
        ),
    },
    {
        "question": "What are the meal per-diem amounts for breakfast, lunch, and dinner while traveling?",
        "ground_truth": (
            "The meal per-diem amounts are $20 for breakfast, $25 for lunch, and $40 for dinner."
        ),
    },
    {
        "question": "In which cities does NovaTech have offices?",
        "ground_truth": (
            "NovaTech has offices in Austin, Texas; Denver, Colorado; and Portland, Oregon."
        ),
    },
    # --- Context-dependent / retrieval-sensitive questions ---
    {
        "question": "When do new employees become eligible for health benefits?",
        "ground_truth": (
            "New employees become eligible for health benefits on the first day of the month "
            "following their hire date."
        ),
    },
    {
        "question": "After how many months of employment does NovaTech begin matching 401(k) contributions?",
        "ground_truth": (
            "After 6 months of employment, NovaTech matches 50% of employee contributions, "
            "up to 6% of annual salary."
        ),
    },
    {
        "question": "How many unused PTO days may be carried over to the next calendar year?",
        "ground_truth": "Unused PTO may be carried over up to a maximum of 5 days.",
    },
    {
        "question": "How quickly must a suspected security incident be reported after discovery?",
        "ground_truth": (
            "Suspected security incidents must be reported within 1 hour of discovery."
        ),
    },
    {
        "question": "What are the core collaboration hours at NovaTech?",
        "ground_truth": (
            "Core collaboration hours for all employees are 11:00 AM to 3:00 PM Central Time."
        ),
    },
    # --- Challenging questions (easy to retrieve the wrong nearby policy) ---
    {
        "question": "Does NovaTech reimburse monthly home internet costs for remote employees?",
        "ground_truth": "No. NovaTech does not reimburse monthly home internet costs.",
    },
    {
        "question": "Can employees store customer data in a personal Google Drive account?",
        "ground_truth": (
            "No. Customer data must not be stored on personal cloud drives such as "
            "personal Google Drive or Dropbox accounts."
        ),
    },
    {
        "question": "Is alcohol reimbursable during business travel?",
        "ground_truth": (
            "Alcohol is not reimbursable unless it is part of an approved customer dinner "
            "and listed separately with a business justification."
        ),
    },
    {
        "question": "What is the People Operations contact email listed for onboarding?",
        "ground_truth": "The People Operations contact is people@novatech.example.",
    },
    # --- Unanswerable questions (not in the documents) ---
    {
        "question": "What is the starting salary for a junior software engineer at NovaTech?",
        "ground_truth": (
            "The documents do not provide salary bands or starting salaries for any role."
        ),
    },
    {
        "question": "Does NovaTech offer on-site childcare at the Austin headquarters?",
        "ground_truth": (
            "The documents do not mention on-site childcare or childcare benefits."
        ),
    },
    {
        "question": "What is NovaTech's stock ticker symbol?",
        "ground_truth": (
            "The documents do not mention a stock ticker symbol or public listing status."
        ),
    },
]