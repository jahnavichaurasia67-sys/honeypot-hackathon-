conversation_memory = {}
def add_message(conversation_id, role, message):
    conversation_memory.setdefault(conversation_id, [])
    conversation_memory[conversation_id].append({
        "role": role,
        "message": message
    })
    def get_conversation(conversation_id):
        return
    conversation_memory.get(conversation_id,[])
