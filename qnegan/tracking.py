"""Experiment tracking: MLflow when installed (or forced), JSON-lines always."""
import json
import os
import time


class Tracker:
    def __init__(self, run_dir, run_name, params, mode="auto"):
        self.run_dir = run_dir
        os.makedirs(run_dir, exist_ok=True)
        self.path = os.path.join(run_dir, "metrics.jsonl")
        open(self.path, "w").close()
        self.mlflow = None
        if mode in ("auto", True, "true", "on"):
            try:
                import mlflow
                mlflow.set_experiment("qnegan-finance")
                mlflow.start_run(run_name=run_name)
                mlflow.log_params(_flatten(params))
                self.mlflow = mlflow
            except ImportError:
                if mode != "auto":
                    raise
        with open(os.path.join(run_dir, "config.json"), "w") as f:
            json.dump(params, f, indent=2)

    def log(self, metrics, step=None, prefix=""):
        rec = {"time": time.time(), "step": step, **{prefix + k: v for k, v in metrics.items()}}
        with open(self.path, "a") as f:
            f.write(json.dumps(rec) + "\n")
        if self.mlflow:
            num = {prefix + k: float(v) for k, v in metrics.items() if isinstance(v, (int, float))}
            self.mlflow.log_metrics(num, step=step)

    def artifact(self, path):
        if self.mlflow:
            self.mlflow.log_artifact(path)

    def close(self):
        if self.mlflow:
            self.mlflow.end_run()


def _flatten(d, prefix=""):
    out = {}
    for k, v in d.items():
        key = f"{prefix}{k}"
        if isinstance(v, dict):
            out.update(_flatten(v, key + "."))
        else:
            out[key] = str(v)[:250]
    return out
