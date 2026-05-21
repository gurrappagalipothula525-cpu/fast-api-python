def department_entity(item):
    return {
        "id": str(item["_id"]),
        "name": item["department_name"]
    }

def departments_entity(entity):
    return [department_entity(item) for item in entity]