"""Shared helpers: call Ollama, and run SQL in openGauss through gsql in the container."""
import json
import subprocess
import urllib.request

EMBED_MODEL = "all-minilm"
LLM_MODEL = "deepseek-r1:1.5b"


def ollama(path, body):
    request = urllib.request.Request("http://127.0.0.1:11434/api/" + path, json.dumps(body).encode(),
                                     {"Content-Type": "application/json"})
    with urllib.request.urlopen(request, timeout=600) as reply:
        return json.loads(reply.read())


def embed(texts):
    """Turn each text into a list of 384 numbers."""
    return ollama("embed", {"model": EMBED_MODEL, "input": texts})["embeddings"]


def to_vector(numbers):
    """Write an embedding the way openGauss reads it: [0.1,0.2,...]"""
    return "[" + ",".join(f"{x:.6f}" for x in numbers) + "]"


def ask_llm(prompt):
    reply = ollama("generate", {"model": LLM_MODEL, "prompt": prompt, "stream": False,
                                "options": {"temperature": 0, "seed": 42, "num_predict": 2000}})["response"]
    return reply.split("</think>")[-1].strip() or "(no answer: the model was still thinking at 2,000 tokens)"


def run_sql(sql):
    """Run SQL and return the output lines. Columns are separated by a tab."""
    command = ["docker", "exec", "-i", "og7e", "su", "-", "omm", "-c",
               "gsql -d cit6234 -p 5432 -q -t -A -F $'\\t' -v ON_ERROR_STOP=1"]
    done = subprocess.run(command, input=sql.encode("utf-8"), capture_output=True)
    if done.returncode != 0:
        raise SystemExit(done.stderr.decode("utf-8"))
    return done.stdout.decode("utf-8").splitlines()


def quote(text):
    return "'" + text.replace("'", "''") + "'"
