from agent.generator import generate_dockerfile

def improve(app, report):
    prompt = f"""
Improve the Dockerfile based on this report:

{report}

Return only the improved Dockerfile.
"""
    return generate_dockerfile(prompt)