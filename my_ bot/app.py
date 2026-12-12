import os
import staypresent
if _name_ == "_main_":
  port = int(os.environ.get("PORT", 8080))
  staypresent.run("bot.py", port=port)
