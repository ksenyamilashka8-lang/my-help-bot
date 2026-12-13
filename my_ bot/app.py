import os
import staypresent
if __name__ == "__main__":
  staypresent.cron("https://my-help-bot.onrender.com", interval=240)
  port = int(os.environ.get("PORT", 8080))
  staypresent.run("bot.py", port=port)
