def create_question_log(student_name, question, answer, status):
    return {
        "student_name": student_name,
        "question": question,
        "answer": answer,
        "status": status
    }

def save_log_to_bigquery(log_record):
    # Later this will connect to BigQuery.
    # For today, just print the record to understand the flow.
    print("This record will be inserted into BigQuery:")
    print(log_record)

# Test it
sample_log = create_question_log(
    "Arun",
    "What is Python?",
    "Python is a programming language.",
    "answered"
)
save_log_to_bigquery(sample_log)