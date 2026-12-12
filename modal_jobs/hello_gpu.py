"""10-second check that Modal works and that GPU credits can be spent (costs a few cents).

    modal run modal_jobs/hello_gpu.py
"""
import modal

app = modal.App("s1-hello")


@app.function(gpu="T4", timeout=120)
def hello():
    import subprocess
    return subprocess.run(["nvidia-smi", "--query-gpu=name,memory.total", "--format=csv,noheader"],
                          capture_output=True, text=True).stdout.strip()


@app.local_entrypoint()
def main():
    print("GPU OK:", hello.remote())
