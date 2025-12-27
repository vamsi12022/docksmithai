def optimize_rules(app):
    rules = []
    if app["type"] == "python":
        rules.append("Use python:3.12-slim runtime")
        rules.append("Enable multi-stage builds")
        rules.append("Install only runtime dependencies")
        rules.append("Create non-root user")
        rules.append("Remove build tools from final image")
    return "\n".join(rules)