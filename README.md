<p align="center"><img src="assets/banner.jpg" alt="A chat bubble trapped in a jar breaks out, grows hands, and asks before it sends an email" width="100%"></p>

<h1 align="center">AI Agent = LLM + tools + loop + موافقتك</h1>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-141B2D" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/LangChain-1.x-7FC8BC" alt="LangChain 1.x">
  <img src="https://img.shields.io/badge/Runs-locally%20%26%20free-E8C25A" alt="Runs locally and free">
  <img src="https://img.shields.io/badge/License-MIT-5B6B80" alt="MIT license">
</p>

<p align="center"><a href="#-بالعربي">بالعربي</a> · <a href="#-english">English</a> · <a href="https://www.instagram.com/bilal.insidetech.ai/">Instagram</a></p>

---

## 🇸🇾 بالعربي

<div dir="rtl">

الشات العادي بيعطيك نص، وإنت بتنسخ وبتلزق. الـ **agent** بيشتغل عنك: بيقرا إيميلاتك، بيشوف الكالندر، بيكتب الرد، وقبل ما يبعت **بيوقف وبيسألك**.

هاد أصغر مثال كامل، من فيديو «ChatGPT بلا إيدين».

> الإيميلات هون للتجربة بس، ما بينبعت شي عن جد.

### المعادلة بالكود

| بالفيديو | بالكود |
|---|---|
| 🧠 **المخ** = LLM | `model=` |
| 🖐️ **الإيدين** = tools | `read_inbox`، `check_calendar`، `send_email` |
| 🔁 **بيعيد** = loop | `create_agent` بيعملها لحالو |
| ✅ **موافقتك** | `HumanInTheLoopMiddleware` |

### كيف تشغلو

1. نزّل [Python](https://www.python.org/downloads/) و [Ollama](https://ollama.com/download) (مجاني، والموديل بيشتغل على جهازك).
2. نزّل المشروع: الزر الأخضر **Code** ثم **Download ZIP**، وفك الضغط.
3. افتح الـ terminal جوّا المجلد واكتب:

</div>

```bash
ollama pull qwen3
pip install -r requirements.txt
python agent.py
```

<div dir="rtl">

4. لما يسألك `Send it? (y/n)` اكتب `y` لتوافق أو `n` لترفض.

**جهازك ضعيف؟** جرّب موديل أصغر. بيغلط أكتر، وهاد بالزبط ليش لازم موافقتك 😉

</div>

```powershell
ollama pull qwen3:1.7b
$env:MODEL="ollama:qwen3:1.7b"; python agent.py     # Windows PowerShell
MODEL=ollama:qwen3:1.7b python agent.py             # Mac / Linux
```

<div dir="rtl">

### كمّل عليه

- ضيف إيميل جديد بـ `INBOX`.
- ضيف أداة جديدة: أي function بـ Python مع وصف قصير، وحطها بـ `tools=[...]`.

عندك سؤال؟ افتح Issue هون أو اكتبلي على [إنستغرام](https://www.instagram.com/bilal.insidetech.ai/).

</div>

---

## 🇬🇧 English

A chatbot gives you text and you do the copy-pasting. An **agent** does the work: it reads your inbox, checks your calendar, writes the reply, and **stops to ask you** before it sends anything. This is the smallest complete example of that idea. The inbox is fake, so nothing is really sent.

```mermaid
flowchart LR
    U([You]) --> L[LLM decides the next step]
    L -->|uses a tool| T[read_inbox · check_calendar]
    T -->|result| L
    L -->|wants to send| H{Your approval}
    H -->|yes| S[send_email]
    H -->|no| L
    S --> L
    L --> D([Done])
```

### Run it

```bash
ollama pull qwen3                  # free local model, a few GB
pip install -r requirements.txt
python agent.py
```

Any other LangChain model works too: set the `MODEL` environment variable, e.g. `MODEL=ollama:qwen3:1.7b` for weaker computers.

### Files

| File | What it is |
|---|---|
| [`agent.py`](agent.py) | The whole agent in one file |
| [`tests/test_agent.py`](tests/test_agent.py) | Proves that an email is only sent after you approve (`pip install pytest`, then `python -m pytest`) |

## License

[MIT](LICENSE) © Belal Abulabn
