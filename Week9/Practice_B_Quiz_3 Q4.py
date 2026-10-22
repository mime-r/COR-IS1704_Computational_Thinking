def get_project_summaries(projects):
    completed_list = []
    for record in projects:
        project_name, completed_task_names, number_of_pending_tasks = record[0], [], 0
        for task in record[1]:
            if task[1]:
                completed_task_names.append(task[0])
            else:
                number_of_pending_tasks += 1
        completed_list.append((project_name, completed_task_names, number_of_pending_tasks))
    return completed_list


def display_project_summaries(projects):
    completed_list = get_project_summaries(projects)
    print("Project task summary:")

    for element in completed_list:
        task_num_constructor = ""
        if element[2] == 0:
            task_num_constructor = "No pending task"
        else:
            task_num_constructor = f"{element[2]} Pending tasks"
        print(f"{element[0]}: Completed tasks {element[1]} - {task_num_constructor}")


data = [
    (
        'Website',
        [('Design', True), ('Testing', False), ('Launch', False)] 
    ),
    (
        'Survey',
        [('Questions', True), ('Responses', True)] 
    ),
    (
        'Poster',
        [('Draft', False), ('Print', True), ('Display', True)] 
    ),
    (
        'Database',
        [('Tables', False), ('Queries', False)] 
    )
]

display_project_summaries(data)