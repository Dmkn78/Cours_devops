import json

items = []
for name, image, port, env, command in [
    ("stt", "atelier-stt:lab", 8001, {"STT_BACKEND": "fixture"}, None),
    ("model", "atelier-processor:lab", 8000, {},
     ["uvicorn", "services.stub:app", "--host", "0.0.0.0", "--port", "8000"]),
    ("processor", "atelier-processor:lab", 8002, {"LLM_LOCAL_URL": "http://model:8000/v1"}, None),
]:
    labels = {"app": name}
    container = {
        "name": name, "image": image, "imagePullPolicy": "Never",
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
