from agent.analyzer import analyze_project
from agent.optimizer import optimize_rules
from agent.generator import generate_dockerfile
from agent.metrics import build_image, image_size
from agent.security import scan
from agent.loop import improve
from agent.report import create

def run_agent(path):
    app = analyze_project(path)
    rules = optimize_rules(app)

    dockerfile = generate_dockerfile(f"{app}\n{rules}")
    open("Dockerfile", "w").write(dockerfile)

    for _ in range(2):
        bt = build_image("docksmith")
        size = image_size("docksmith")
        sec = scan("docksmith")

        report = create(bt, size, sec)
        dockerfile = improve(app, report)
        open("Dockerfile", "w").write(dockerfile)

    return report