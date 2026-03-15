def extract_email_from_subject(subject: str) -> str:
    email_pattern  = r " compalint: [a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+"
    emails = re.findall(email_pattern, subject)
    return match.group(0) if emails else None


class extract_email_pattern(langGraph.FunctionNode):
    def execute(self, subject: str):
        return{ "email": extract_email_from_subject(subject)}

graph = langgraph.Graph()
graph.add_node("extracting_email", extract_email_pattern())
