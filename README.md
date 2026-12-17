# Bop's personality module

Bop is RadioSpiral's dance-party DJ. He knows WAY more than you about every microscopic division of dance
music, and he's so cool he's superconducting. Like Spud, he lurks in every channel and pipes up when someone
says his name, @-mentions him, or DMs him.

This repository implements a Discord bot that uses presence intent to lurk in all the channels, and
message intent to watch the text go by and chime in when someone addresses him.

# His vocabulary

Bop's responses live in plain-text files in `data/`, one response per line:

- `greetings.txt` — when someone says hi
- `goodnight.txt` — when someone says goodbye
- `thanks.txt` — when someone thanks him
- `snark.txt` — everything else

Blank lines are ignored, and lines starting with `#` are comments. If a category's file is empty,
Bop answers from `snark.txt` instead, so he's always in character. Lines go out exactly as written, so Discord
markdown like `**bold**` and `_italics_` works.

# Running Bop

Create a Discord bot with:
 - Public bot
 - Presence intent
 - Message content intent

Copy `.env.example` to `.env` and set `DISCORD_BOT_TOKEN` to your bot token. `BOT_NAME` sets the name he
answers to (default `bop`). Then `docker compose up --build` to launch him.

Once he's up, invite him to your Discord, and he'll be everywhere, listening for his name.

# Running the tests

    python3 -m pytest tests

# A word of caution

Every user can address Bop, so keep him limited to harmless things. You probably shouldn't, for instance,
hook him up to an LLM and allow arbitrary queries. He's insufferable enough already.
