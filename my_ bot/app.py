import os
import staypresent
if __name__ == "__main__":
  port = int(os.environ.get("PORT", 8080))
  staypresent.run("bot.py", port=port)
