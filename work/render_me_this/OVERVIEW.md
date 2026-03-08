# render_me_this
- Category: WEB (Medium)
- Challenge ID: `chal-9s52htnik`

## What I did
- Used Jinja SSTI in `name` reflection.
- Leveraged `cycler.__init__.__globals__.os.popen(...)` for command execution.
- Bypassed `flag` blacklist by reading with wildcard path `/app/f*`.

## Why it works
- User input is directly embedded into `render_template_string`.
- Blacklist is substring-based and easy to bypass with equivalent expressions.

## Files
- `solve.py`: SSTI payload, command execution, flag extraction.
