
def verify_context(context):

    if not context:
        return False

    for item in context:
        if item["text"].strip():
            return True

    return False


def format_sources(context):

    sources = []

    for item in context:

        source_info = (
            f'{item["source"]} '
            f'(Page {item["page"]})'
        )

        if source_info not in sources:
            sources.append(source_info)

    return sources
