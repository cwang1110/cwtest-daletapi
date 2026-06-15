from app.dalet import DaletClient, DaletClientError
from app.intent import extract_title_id


async def answer_chat_message(message: str, dalet_client: DaletClient) -> str:
    title_id = extract_title_id(message)
    if title_id is None:
        return "I can retrieve script content by title ID. Try: Please give me the script content of title ID 1234."

    try:
        script_content = await dalet_client.get_script_content(title_id)
    except DaletClientError as exc:
        return f"I could not retrieve script content for title ID {title_id}: {exc}"

    return f"Script content for title ID {title_id}:\n\n{script_content}"
