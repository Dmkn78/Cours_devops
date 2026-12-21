import argparse
import json
import re

def local_digest(value):
    if not re.fullmatch(r"localhost:5000/[a-z][a-z0-9-]*@sha256:[a-f0-9]{64}", value):
        raise argparse.ArgumentTypeError("attendu : image par digest dans le registre éphémère localhost:5000")
    return value


parser = argparse.ArgumentParser(description="Générer le cluster de laboratoire avec ou sans registre local")
parser.add_argument("--stt-image", type=local_digest)
parser.add_argument("--processor-image", type=local_digest)
args = parser.parse_args()
if bool(args.stt_image) != bool(args.processor_image):
    parser.error("Passer les deux digests ensemble")
stt_image = args.stt_image or "atelier-stt:lab"
processor_image = args.processor_image or "atelier-processor:lab"
pull_policy = "IfNotPresent" if args.stt_image else "Never"
items = []
for name, image, port, env, command in [
    ("stt", stt_image, 8001, {"STT_BACKEND": "fixture"}, None),
    ("model", processor_image, 8000, {},
     ["uvicorn", "services.stub:app", "--host", "0.0.0.0", "--port", "8000"]),
    ("processor", processor_image, 8002, {"LLM_LOCAL_URL": "http://model:8000/v1"}, None),
]:
    labels = {"app": name}
    container = {
        "name": name, "image": image, "imagePullPolicy": pull_policy,
        "ports": [{"containerPort": port}],
        "env": [{"name": k, "value": v} for k, v in env.items()],
        "readinessProbe": {"httpGet": {"path": "/healthz", "port": port}, "periodSeconds": 2},
        "resources": {"requests": {"cpu": "50m", "memory": "64Mi"},
                      "limits": {"cpu": "500m", "memory": "256Mi"}},
        "securityContext": {"allowPrivilegeEscalation": False},
    }
    if command:
        container["command"] = command
    items.append({"apiVersion": "apps/v1", "kind": "Deployment", "metadata": {"name": name},
                  "spec": {"replicas": 1, "selector": {"matchLabels": labels},
                           "template": {"metadata": {"labels": labels},
                                        "spec": {"automountServiceAccountToken": False,
                                                 "containers": [container]}}}})
    items.append({"apiVersion": "v1", "kind": "Service", "metadata": {"name": name},
                  "spec": {"selector": labels, "ports": [{"port": port, "targetPort": port}]}})
print(json.dumps({"apiVersion": "v1", "kind": "List", "items": items}, indent=2))
