import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import main


def sentence_enders(text):
    decimals = re.findall(r"\d\.\d", text)
    return text.count(".") + text.count("!") + text.count("?") - len(decimals)


def run_and_read():
    out = "/tmp/entry_test.txt"
    env = dict(os.environ, OUTPUT=out)
    subprocess.run([sys.executable, "main.py"], cwd=os.path.dirname(os.path.abspath(__file__)), env=env, check=True)
    with open(out, encoding="utf-8") as f:
        return f.read()


def test_gate():
    text = run_and_read()
    assert 1 <= len(text) <= 160, f"gate chars {len(text)}"
    assert text.strip(), "blank"
    assert text.encode("utf-8"), "not utf-8"


def test_one_sentence():
    text = run_and_read()
    assert sentence_enders(text) == 1, f"sentence enders {sentence_enders(text)}"
    assert text == main.TEXT


def test_exact_price_and_day():
    text = run_and_read()
    assert "$58.23" in text, "exact price missing"
    assert "tomorrow" in text, "day missing"


if __name__ == "__main__":
    test_gate()
    test_one_sentence()
    test_exact_price_and_day()
    print("all tests passed")
