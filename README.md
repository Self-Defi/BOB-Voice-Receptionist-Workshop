# Build your own voice receptionist
**B.O.B. Agentic Income workshop edition**

Fork this repository and make a local prototype that answers business FAQs and turns a simulated missed call into a callback. You control your fork and can use, adapt, and sell your own versions under the [MIT License](LICENSE), with its notice retained. Use your own branding; B.O.B. and Self-Defi names and marks are not licensed as trademarks.

## Want a step-by-step AI coach?
[Open the copy-and-paste workshop prompt](WORKSHOP-PROMPT.txt). Paste the entire prompt into any AI assistant you use. It will ask about your device, walk you through your own fork, and stop after you verify the local demo.

## 1. Take ownership
1. Sign in to GitHub. At the top of this repository, select **Fork**.
2. Choose your GitHub account as **Owner** and select **Create fork**. Verify that the repository address starts with your username.
3. In your fork, edit `demo.json` with the pencil icon. Customize the business name, greeting, hours, services, area, and callback instructions. Preserve the JSON punctuation and commit the change to your fork. Use fictional information only.

## 2. Run your copy
Use Python 3.12+, Git, and a browser. No Python packages or paid provider accounts are needed. Copy your fork’s HTTPS address from **Code**, then run these commands (replace the URL and directory with your own):

```text
git clone https://github.com/YOUR-USERNAME/YOUR-REPO.git
cd YOUR-REPO
```

On macOS/Linux: `python3 app.py --demo`  
On Windows: `py -3 app.py --demo`

Open **http://127.0.0.1:8080** on the same computer. Keep the terminal open and the temporary operator key private. The business profile is loaded when a new demo database is created. If you edit the profile later, use the operator dashboard or restart with a new file: `python3 app.py --demo --db data/demo-new.sqlite3` (replace `python3` with `py -3` on Windows).

## 3. Prove the workflow
- In **Simulate inbound turn**, ask “What are your hours?” and check the answer against your profile.
- Enter “I need a person to call me back,” with fictional caller **Casey Demo** and **602-555-0100**.
- Unlock **Operator access** with the key from your terminal. Find the pending callback and resolve it. Save your fork URL and a screenshot with no sensitive information.
- On a phone or without Python? Save your fork and profile changes now; run the local demo when you have a computer.

This starter is a deterministic local simulator, not a live phone service or language model. Browser voice features are optional and depend on browser capabilities. Use synthetic data only, keep it on localhost, and never commit operator keys, local databases, or customer records. Production telephony, hosting, AI, privacy and consent require separate work.

## Verify
`python3 -m unittest -v` (Windows: `py -3 -m unittest -v`).
