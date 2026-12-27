def add_task(tasks, title):
    # BUG: Newly added tasks are mistakenly marked done=True instead of False
    tasks.append({"title": title, "done": True})
    return tasks
