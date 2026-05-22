# 📤 How to Upload Your Project to GitHub

Follow these steps to push your PyBot project to GitHub.

---

## ✅ Step 1 — Install Git

Download from: https://git-scm.com/downloads  
Check if installed:
```bash
git --version
```

---

## ✅ Step 2 — Create a GitHub Account

Go to https://github.com and sign up (free).

---

## ✅ Step 3 — Create a New Repository on GitHub

1. Click the **+** icon (top right) → **New repository**
2. Name it: `python-chatbot`
3. Set to **Public**
4. ❌ Do NOT check "Add README" (we already have one)
5. Click **Create repository**

---

## ✅ Step 4 — Set Up Git on Your Computer

Open terminal / command prompt and run:

```bash
git config --global user.name "Your Name"
git config --global user.email "your@email.com"
```

---

## ✅ Step 5 — Push Your Project

Navigate to your project folder and run:

```bash
# Go into your project folder
cd path/to/chatbot

# Initialize git
git init

# Add all files
git add .

# Save a snapshot (commit)
git commit -m "🤖 Initial commit - PyBot chatbot"

# Connect to your GitHub repo (replace YOUR_USERNAME)
git remote add origin https://github.com/YOUR_USERNAME/python-chatbot.git

# Push to GitHub
git branch -M main
git push -u origin main
```

---

## ✅ Step 6 — Pin the Repo on Your Profile

1. Go to your GitHub profile page
2. Click **Customize your pins**
3. Select `python-chatbot`
4. Click **Save pins**

---

## 🎉 Done! Your project is now live on GitHub!

Share your repo link: `https://github.com/YOUR_USERNAME/python-chatbot`
