def ask_question(question):
    answer = search_faq(question)
    log = create_log(question, answer)
    save_log_to_bigquery(log)
    return answer