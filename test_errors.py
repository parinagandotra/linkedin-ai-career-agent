from orchestrator import run_agent

counter = {"flaky": 0, "bad": 0, "quota": 0}


def flaky(text):
    counter["flaky"] += 1
    if counter["flaky"] == 1:
        raise ValueError("broken JSON")
    return {"a": 1}


def always_bad(text):
    counter["bad"] += 1
    raise ValueError("broken JSON")


def quota_hit(text):
    counter["quota"] += 1
    raise RuntimeError("429 RESOURCE_EXHAUSTED")


print(run_agent("flaky", flaky, ["a"], "x"), "calls:", counter["flaky"])
print(run_agent("bad", always_bad, ["a"], "x"), "calls:", counter["bad"])
print(run_agent("quota", quota_hit, ["a"], "x"), "calls:", counter["quota"])