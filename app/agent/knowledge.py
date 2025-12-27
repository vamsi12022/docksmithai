def load_knowledge():
    with open("knowledge/docker_rules.md") as a, open("knowledge/security_rules.md") as b:
        return a.read() + "\n" + b.read()